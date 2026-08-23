def normalize_auth_event(raw):
    """
    Normalize a raw authentication event from:
        - Okta
        - Microsoft Entra ID
        - Ping Identity

    Input:
        raw -> Python dictionary containing one raw provider event

    Output:
        Python dictionary using the common authentication-event schema
    """

    # ============================================================
    # 1. COMMON OUTPUT SCHEMA
    # ============================================================

    def base_event():
        return {
            "event_id": None,
            "timestamp": None,
            "provider": None,
            "event_type": None,

            "user_id": None,
            "application_id": None,

            "result": None,
            "error_code": None,
            "failure_reason": None,

            "auth_method": None,
            "mfa_status": None,

            "device_id": None,
            "device_status": None,

            "ip_address": None,
            "location": None,

            "policy_id": None,
            "policy_result": None,

            "risk_level": None,

            "correlation_id": None,
            "session_id": None,

            "provider_metadata": {}
        }

    # ============================================================
    # 2. PROVIDER DETECTION
    # ============================================================

    def detect_provider(data):

        # ----------------------------
        # Microsoft Entra ID
        # ----------------------------
        if (
            "createdDateTime" in data
            and "userPrincipalName" in data
            and "deviceDetail" in data
            and "conditionalAccessStatus" in data
        ):
            return "ENTRA_ID"

        # ----------------------------
        # Okta
        # ----------------------------
        if (
            "uuid" in data
            and "published" in data
            and "actor" in data
            and "outcome" in data
            and "authenticationContext" in data
        ):
            return "OKTA"

        # ----------------------------
        # Ping Identity
        # ----------------------------
        if (
            "transactionId" in data
            and "authentication" in data
            and "user" in data
            and "application" in data
        ):
            return "PING_IDENTITY"

        return "UNKNOWN"

    provider = detect_provider(raw)

    if provider == "UNKNOWN":
        raise ValueError(
            "Unable to identify authentication provider. "
            "Expected Okta, Microsoft Entra ID, or Ping Identity event."
        )

    # ============================================================
    # 3. OKTA NORMALIZATION
    # ============================================================

    if provider == "OKTA":

        event = base_event()

        actor = raw.get("actor", {})
        client = raw.get("client", {})
        outcome = raw.get("outcome", {})
        auth_context = raw.get("authenticationContext", {})
        transaction = raw.get("transaction", {})

        user_agent = client.get("userAgent", {})

        event["event_id"] = raw.get("uuid")

        event["timestamp"] = raw.get("published")

        event["provider"] = "OKTA"

        # Event type
        raw_event_type = raw.get("eventType", "")

        if (
            outcome.get("result") == "FAILURE"
            or "failure" in raw_event_type.lower()
            or "authentication" in raw_event_type.lower()
        ):
            event["event_type"] = "AUTHENTICATION_FAILURE"
        else:
            event["event_type"] = "AUTHENTICATION_EVENT"

        # User
        event["user_id"] = actor.get("id")

        # Application
        event["application_id"] = None

        # Authentication result
        result = outcome.get("result")

        if result:
            event["result"] = result.upper()

        # Failure information
        event["failure_reason"] = outcome.get("reason")

        # Authentication method
        event["auth_method"] = auth_context.get(
            "credentialType"
        )

        # MFA
        if "mfa" in raw_event_type.lower():
            if outcome.get("result") == "FAILURE":
                event["mfa_status"] = "FAILED"
            elif outcome.get("result") == "SUCCESS":
                event["mfa_status"] = "PASSED"
            else:
                event["mfa_status"] = "UNKNOWN"

        # Device information
        event["device_id"] = None
        event["device_status"] = None

        # Network
        event["ip_address"] = client.get("ipAddress")

        # Location
        event["location"] = None

        # Policy
        event["policy_id"] = None
        event["policy_result"] = None

        # Risk
        event["risk_level"] = None

        # Correlation
        event["correlation_id"] = transaction.get("id")

        event["session_id"] = None

        # Preserve useful provider-specific information
        event["provider_metadata"] = {
            "login": actor.get("login"),
            "browser": user_agent.get("browser"),
            "os": user_agent.get("os"),
            "zone": client.get("zone"),
            "authentication_provider":
                auth_context.get("authenticationProvider"),
            "raw_event_type": raw_event_type,
            "request_id": (
                raw.get("debugContext", {})
                   .get("debugData", {})
                   .get("requestId")
            )
        }

        return event

    # ============================================================
    # 4. MICROSOFT ENTRA ID NORMALIZATION
    # ============================================================

    if provider == "ENTRA_ID":

        event = base_event()

        status = raw.get("status", {})
        device = raw.get("deviceDetail", {})
        location = raw.get("location", {})

        event["event_id"] = raw.get(
            "id",
            raw.get("correlationId")
        )

        event["timestamp"] = raw.get(
            "createdDateTime"
        )

        event["provider"] = "ENTRA_ID"

        event["event_type"] = "AUTHENTICATION_FAILURE"

        # User
        event["user_id"] = raw.get("userId")

        # Application
        event["application_id"] = raw.get("appId")

        # Result
        error_code = status.get("errorCode")

        if error_code is not None and error_code != 0:
            event["result"] = "FAILURE"
        else:
            event["result"] = "SUCCESS"

        # Error
        if error_code is not None:
            event["error_code"] = str(error_code)

        event["failure_reason"] = status.get(
            "failureReason"
        )

        # Authentication
        event["auth_method"] = "PASSWORD"

        authentication_requirement = raw.get(
            "authenticationRequirement"
        )

        if authentication_requirement == (
            "multiFactorAuthentication"
        ):
            event["mfa_status"] = "REQUIRED"
        else:
            event["mfa_status"] = "NOT_REQUIRED"

        # Device
        event["device_id"] = device.get(
            "deviceId"
        )

        is_managed = device.get(
            "isManaged"
        )

        is_compliant = device.get(
            "isCompliant"
        )

        if is_managed and is_compliant:
            event["device_status"] = (
                "MANAGED_COMPLIANT"
            )

        elif is_managed:
            event["device_status"] = "MANAGED"

        elif is_compliant:
            event["device_status"] = "COMPLIANT"

        else:
            event["device_status"] = None

        # Network
        event["ip_address"] = raw.get(
            "ipAddress"
        )

        # Location
        city = location.get("city")
        country = location.get(
            "countryOrRegion"
        )

        if city or country:
            event["location"] = ", ".join(
                x for x in [city, country]
                if x
            )

        # Conditional Access
        event["policy_result"] = raw.get(
            "conditionalAccessStatus"
        )

        # Risk
        event["risk_level"] = raw.get(
            "riskLevelDuringSignIn"
        )

        # Correlation/session
        event["correlation_id"] = raw.get(
            "correlationId"
        )

        event["session_id"] = raw.get(
            "sessionId"
        )

        # Provider-specific information
        event["provider_metadata"] = {
            "user_principal_name":
                raw.get("userPrincipalName"),

            "app_display_name":
                raw.get("appDisplayName"),

            "client_app":
                raw.get("clientAppUsed"),

            "browser":
                device.get("browser"),

            "operating_system":
                device.get("operatingSystem"),

            "authentication_requirement":
                authentication_requirement
        }

        return event

    # ============================================================
    # 5. PING IDENTITY NORMALIZATION
    # ============================================================

    if provider == "PING_IDENTITY":

        event = base_event()

        user = raw.get("user", {})
        application = raw.get(
            "application", {}
        )
        client = raw.get("client", {})
        authentication = raw.get(
            "authentication", {}
        )
        policy = raw.get("policy", {})

        event["event_id"] = raw.get("id")

        event["timestamp"] = raw.get(
            "timestamp"
        )

        event["provider"] = "PING_IDENTITY"

        event["event_type"] = (
            "AUTHENTICATION_FAILURE"
        )

        # User
        event["user_id"] = user.get("id")

        # Application
        event["application_id"] = (
            application.get("id")
        )

        # Authentication result
        result = authentication.get(
            "status"
        )

        if result:
            event["result"] = result.upper()

        # Failure
        event["failure_reason"] = (
            authentication.get("reason")
        )

        # Authentication method
        event["auth_method"] = (
            authentication.get("method")
        )

        # MFA
        event["mfa_status"] = "NOT_ATTEMPTED"

        # Device
        event["device_id"] = None
        event["device_status"] = None

        # Network
        event["ip_address"] = client.get(
            "ip"
        )

        # Location
        event["location"] = None

        # Policy
        event["policy_id"] = policy.get(
            "id"
        )

        event["policy_result"] = policy.get(
            "result"
        )

        # Risk
        event["risk_level"] = None

        # Correlation
        event["correlation_id"] = raw.get(
            "transactionId"
        )

        event["session_id"] = None

        # Provider-specific information
        event["provider_metadata"] = {
            "username": user.get(
                "username"
            ),

            "application_name":
                application.get("name"),

            "user_agent":
                client.get("userAgent")
        }

        return event

    # ============================================================
    # SAFETY FALLBACK
    # ============================================================

    raise ValueError(
        f"Provider '{provider}' is not supported."
    )

normalized = normalize_auth_event()