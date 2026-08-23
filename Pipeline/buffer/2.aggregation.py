from aggregate import aggregate_events
events = [
    # =========================
    # OKTA EVENTS
    # =========================

    {
        "event_id": "okta-001",
        "timestamp": "2026-08-23T09:00:01Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U001",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D001",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.1",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C001",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-002",
        "timestamp": "2026-08-23T09:00:02Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U002",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D002",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.2",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C002",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-003",
        "timestamp": "2026-08-23T09:00:03Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U003",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D003",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.3",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C003",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-004",
        "timestamp": "2026-08-23T09:00:04Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U004",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D004",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.4",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C004",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-005",
        "timestamp": "2026-08-23T09:00:05Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U005",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D005",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.5",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C005",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-006",
        "timestamp": "2026-08-23T09:00:06Z",
        "provider": "OKTA",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U006",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D006",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.6",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": "HIGH",
        "correlation_id": "C006",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-007",
        "timestamp": "2026-08-23T09:00:07Z",
        "provider": "OKTA",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U007",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D007",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.7",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": "HIGH",
        "correlation_id": "C007",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-008",
        "timestamp": "2026-08-23T09:00:08Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U008",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D008",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.8",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C008",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-009",
        "timestamp": "2026-08-23T09:00:09Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U009",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D009",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.9",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C009",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-010",
        "timestamp": "2026-08-23T09:00:10Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_SUCCESS",
        "user_id": "U010",
        "application_id": "APP002",
        "result": "SUCCESS",
        "error_code": None,
        "failure_reason": None,
        "auth_method": "PASSWORD",
        "mfa_status": "PASSED",
        "device_id": "D010",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.10",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": "LOW",
        "correlation_id": "C010",
        "session_id": "S010",
        "provider_metadata": {}
    },


    # =========================
    # ENTRA ID EVENTS
    # =========================

    {
        "event_id": "entra-011",
        "timestamp": "2026-08-23T09:00:11Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U011",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D011",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.11",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C011",
        "session_id": "S011",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-012",
        "timestamp": "2026-08-23T09:00:12Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U012",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D012",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.12",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C012",
        "session_id": "S012",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-013",
        "timestamp": "2026-08-23T09:00:13Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U013",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D013",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.13",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C013",
        "session_id": "S013",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-014",
        "timestamp": "2026-08-23T09:00:14Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U014",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D014",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.14",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C014",
        "session_id": "S014",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-015",
        "timestamp": "2026-08-23T09:00:15Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U015",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D015",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.15",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C015",
        "session_id": "S015",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-016",
        "timestamp": "2026-08-23T09:00:16Z",
        "provider": "ENTRA_ID",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U016",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50053",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D016",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.16",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "BLOCKED",
        "risk_level": "HIGH",
        "correlation_id": "C016",
        "session_id": "S016",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-017",
        "timestamp": "2026-08-23T09:00:17Z",
        "provider": "ENTRA_ID",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U017",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50053",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D017",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.17",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "BLOCKED",
        "risk_level": "HIGH",
        "correlation_id": "C017",
        "session_id": "S017",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-018",
        "timestamp": "2026-08-23T09:00:18Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U018",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D018",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.18",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C018",
        "session_id": "S018",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-019",
        "timestamp": "2026-08-23T09:00:19Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U019",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D019",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.19",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C019",
        "session_id": "S019",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-020",
        "timestamp": "2026-08-23T09:00:20Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_SUCCESS",
        "user_id": "U020",
        "application_id": "APP003",
        "result": "SUCCESS",
        "error_code": None,
        "failure_reason": None,
        "auth_method": "PASSWORD",
        "mfa_status": "PASSED",
        "device_id": "D020",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.20",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "SUCCESS",
        "risk_level": "LOW",
        "correlation_id": "C020",
        "session_id": "S020",
        "provider_metadata": {}
    },


    # =========================
    # PING IDENTITY EVENTS
    # =========================

    {
        "event_id": "ping-021",
        "timestamp": "2026-08-23T09:00:21Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U021",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D021",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.21",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C021",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-022",
        "timestamp": "2026-08-23T09:00:22Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U022",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D022",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.22",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C022",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-023",
        "timestamp": "2026-08-23T09:00:23Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U023",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D023",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.23",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C023",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-024",
        "timestamp": "2026-08-23T09:00:24Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U024",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D024",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.24",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C024",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-025",
        "timestamp": "2026-08-23T09:00:25Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U025",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D025",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.25",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C025",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-026",
        "timestamp": "2026-08-23T09:00:26Z",
        "provider": "PING_IDENTITY",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U026",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D026",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.26",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": "HIGH",
        "correlation_id": "C026",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-027",
        "timestamp": "2026-08-23T09:00:27Z",
        "provider": "PING_IDENTITY",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U027",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D027",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.27",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": "HIGH",
        "correlation_id": "C027",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-028",
        "timestamp": "2026-08-23T09:00:28Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U028",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D028",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.28",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C028",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-029",
        "timestamp": "2026-08-23T09:00:29Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U029",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D029",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.29",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C029",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-030",
        "timestamp": "2026-08-23T09:00:30Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_SUCCESS",
        "user_id": "U030",
        "application_id": "APP003",
        "result": "SUCCESS",
        "error_code": None,
        "failure_reason": None,
        "auth_method": "PASSWORD",
        "mfa_status": "PASSED",
        "device_id": "D030",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.30",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "ALLOW",
        "risk_level": "LOW",
        "correlation_id": "C030",
        "session_id": "S030",
        "provider_metadata": {}
    },


    # =========================
    # MORE MASS-FAILURE EVENTS
    # =========================

    {
        "event_id": "okta-031",
        "timestamp": "2026-08-23T09:00:31Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U031",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D031",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.31",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C031",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-032",
        "timestamp": "2026-08-23T09:00:32Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U032",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D032",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.32",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C032",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-033",
        "timestamp": "2026-08-23T09:00:33Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U033",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D033",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.33",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C033",
        "session_id": "S033",
        "provider_metadata": {}
    },

    {
        "event_id": "entra-034",
        "timestamp": "2026-08-23T09:00:34Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U034",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D034",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.34",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C034",
        "session_id": "S034",
        "provider_metadata": {}
    },

    {
        "event_id": "ping-035",
        "timestamp": "2026-08-23T09:00:35Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U035",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D035",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.35",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C035",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "ping-036",
        "timestamp": "2026-08-23T09:00:36Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U036",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D036",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.36",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C036",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-037",
        "timestamp": "2026-08-23T09:00:37Z",
        "provider": "OKTA",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U037",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D037",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.37",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": "HIGH",
        "correlation_id": "C037",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-038",
        "timestamp": "2026-08-23T09:00:38Z",
        "provider": "ENTRA_ID",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U038",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": "50053",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D038",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.38",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "BLOCKED",
        "risk_level": "HIGH",
        "correlation_id": "C038",
        "session_id": "S038",
        "provider_metadata": {}
    },

    {
        "event_id": "ping-039",
        "timestamp": "2026-08-23T09:00:39Z",
        "provider": "PING_IDENTITY",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U039",
        "application_id": "APP001",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D039",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.39",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": "HIGH",
        "correlation_id": "C039",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-040",
        "timestamp": "2026-08-23T09:00:40Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U040",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D040",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.40",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C040",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-041",
        "timestamp": "2026-08-23T09:00:41Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U041",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D041",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.41",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C041",
        "session_id": "S041",
        "provider_metadata": {}
    },

    {
        "event_id": "ping-042",
        "timestamp": "2026-08-23T09:00:42Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U042",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D042",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.42",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C042",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-043",
        "timestamp": "2026-08-23T09:00:43Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U043",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D043",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.43",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C043",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-044",
        "timestamp": "2026-08-23T09:00:44Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U044",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D044",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.44",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C044",
        "session_id": "S044",
        "provider_metadata": {}
    },

    {
        "event_id": "ping-045",
        "timestamp": "2026-08-23T09:00:45Z",
        "provider": "PING_IDENTITY",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U045",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D045",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.45",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": None,
        "correlation_id": "C045",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-046",
        "timestamp": "2026-08-23T09:00:46Z",
        "provider": "OKTA",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U046",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D046",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.46",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": "HIGH",
        "correlation_id": "C046",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-047",
        "timestamp": "2026-08-23T09:00:47Z",
        "provider": "ENTRA_ID",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U047",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": "50053",
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D047",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.47",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "BLOCKED",
        "risk_level": "HIGH",
        "correlation_id": "C047",
        "session_id": "S047",
        "provider_metadata": {}
    },

    {
        "event_id": "ping-048",
        "timestamp": "2026-08-23T09:00:48Z",
        "provider": "PING_IDENTITY",
        "event_type": "ACCOUNT_LOCKOUT",
        "user_id": "U048",
        "application_id": "APP002",
        "result": "FAILURE",
        "error_code": None,
        "failure_reason": "ACCOUNT_LOCKED",
        "auth_method": "PASSWORD",
        "mfa_status": "NOT_ATTEMPTED",
        "device_id": "D048",
        "device_status": "MANAGED",
        "ip_address": "10.30.1.48",
        "location": "Bengaluru, IN",
        "policy_id": "POL001",
        "policy_result": "DENY",
        "risk_level": "HIGH",
        "correlation_id": "C048",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "okta-049",
        "timestamp": "2026-08-23T09:00:49Z",
        "provider": "OKTA",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U049",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": "E0000068",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "FAILED",
        "device_id": "D049",
        "device_status": "MANAGED",
        "ip_address": "10.10.1.49",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": None,
        "risk_level": None,
        "correlation_id": "C049",
        "session_id": None,
        "provider_metadata": {}
    },

    {
        "event_id": "entra-050",
        "timestamp": "2026-08-23T09:00:50Z",
        "provider": "ENTRA_ID",
        "event_type": "AUTHENTICATION_FAILURE",
        "user_id": "U050",
        "application_id": "APP003",
        "result": "FAILURE",
        "error_code": "50126",
        "failure_reason": "INVALID_CREDENTIALS",
        "auth_method": "PASSWORD",
        "mfa_status": "REQUIRED",
        "device_id": "D050",
        "device_status": "MANAGED_COMPLIANT",
        "ip_address": "10.20.1.50",
        "location": "Bengaluru, IN",
        "policy_id": None,
        "policy_result": "FAILURE",
        "risk_level": "MEDIUM",
        "correlation_id": "C050",
        "session_id": "S050",
        "provider_metadata": {}
    }
]
features = aggregate_events(
    events,
    window_start="2026-08-23T09:00:00Z",
    window_end="2026-08-23T09:01:00Z"
)

import json
from collections import Counter


def aggregate_events(events, window_start=None, window_end=None):
    """
    Aggregate normalized authentication events into
    a feature vector for anomaly detection.

    Input:
        events: list of normalized authentication-event dictionaries

    Output:
        dictionary containing aggregated ML features
    """

    if not events:
        return {
            "window_start": window_start,
            "window_end": window_end,
            "total_auth_attempts": 0,
            "failed_attempts": 0,
            "successful_attempts": 0,
            "unique_users": 0,
            "unique_failed_users": 0,
            "lockout_count": 0,
            "failure_rate": 0.0,
            "failure_velocity": 0.0,
            "unique_applications": 0,
            "unique_devices": 0,
            "unique_ips": 0,
            "mfa_attempts": 0,
            "mfa_failures": 0,
            "mfa_failure_rate": 0.0,
            "error_code_concentration": 0.0,
            "failure_reason_concentration": 0.0,
            "provider_distribution": {},
            "application_distribution": {},
            "failure_reason_distribution": {}
        }

    # ---------------------------------------------------------
    # BASIC COUNTS
    # ---------------------------------------------------------

    total_auth_attempts = len(events)

    failed_events = [
        event for event in events
        if event.get("result", "").upper() == "FAILURE"
    ]

    successful_events = [
        event for event in events
        if event.get("result", "").upper() == "SUCCESS"
    ]

    failed_attempts = len(failed_events)
    successful_attempts = len(successful_events)

    # ---------------------------------------------------------
    # UNIQUE USERS
    # ---------------------------------------------------------

    unique_users = {
        event.get("user_id")
        for event in events
        if event.get("user_id")
    }

    unique_failed_users = {
        event.get("user_id")
        for event in failed_events
        if event.get("user_id")
    }

    # ---------------------------------------------------------
    # LOCKOUT COUNT
    # ---------------------------------------------------------

    lockout_events = [
    event for event in events
    if (
        "LOCKOUT" in str(event.get("event_type") or "").upper()
        or "LOCKED" in str(event.get("failure_reason") or "").upper()
    )
]

    lockout_count = len(lockout_events)

    # ---------------------------------------------------------
    # FAILURE RATE
    # ---------------------------------------------------------

    failure_rate = (
        failed_attempts / total_auth_attempts
        if total_auth_attempts > 0
        else 0.0
    )

    # ---------------------------------------------------------
    # FAILURE VELOCITY
    # ---------------------------------------------------------

    # Default: assume 60-second aggregation window
    window_seconds = 60

    if window_start and window_end:
        try:
            from datetime import datetime

            start = datetime.fromisoformat(
                window_start.replace("Z", "+00:00")
            )

            end = datetime.fromisoformat(
                window_end.replace("Z", "+00:00")
            )

            window_seconds = max(
                (end - start).total_seconds(),
                1
            )

        except Exception:
            window_seconds = 60

    failure_velocity = (
        failed_attempts / window_seconds
    )

    # ---------------------------------------------------------
    # APPLICATIONS
    # ---------------------------------------------------------

    applications = {
        event.get("application_id")
        for event in events
        if event.get("application_id")
    }

    # ---------------------------------------------------------
    # DEVICES
    # ---------------------------------------------------------

    devices = {
        event.get("device_id")
        for event in events
        if event.get("device_id")
    }

    # ---------------------------------------------------------
    # IP ADDRESSES
    # ---------------------------------------------------------

    ips = {
        event.get("ip_address")
        for event in events
        if event.get("ip_address")
    }

    # ---------------------------------------------------------
    # MFA METRICS
    # ---------------------------------------------------------

    mfa_events = [
        event for event in events
        if event.get("mfa_status") not in (
            None,
            "NOT_REQUIRED",
            "NOT_ATTEMPTED"
        )
    ]

    mfa_failures = [
        event for event in mfa_events
        if event.get("mfa_status") == "FAILED"
    ]

    mfa_attempts = len(mfa_events)
    mfa_failure_count = len(mfa_failures)

    mfa_failure_rate = (
        mfa_failure_count / mfa_attempts
        if mfa_attempts > 0
        else 0.0
    )

    # ---------------------------------------------------------
    # ERROR CODE DISTRIBUTION
    # ---------------------------------------------------------

    error_codes = [
        event.get("error_code")
        for event in failed_events
        if event.get("error_code")
    ]

    error_counts = Counter(error_codes)

    if error_codes:
        most_common_error_count = (
            error_counts.most_common(1)[0][1]
        )

        error_code_concentration = (
            most_common_error_count /
            len(error_codes)
        )
    else:
        error_code_concentration = 0.0

    # ---------------------------------------------------------
    # FAILURE REASON DISTRIBUTION
    # ---------------------------------------------------------

    failure_reasons = [
        event.get("failure_reason")
        for event in failed_events
        if event.get("failure_reason")
    ]

    reason_counts = Counter(failure_reasons)

    if failure_reasons:
        most_common_reason_count = (
            reason_counts.most_common(1)[0][1]
        )

        failure_reason_concentration = (
            most_common_reason_count /
            len(failure_reasons)
        )
    else:
        failure_reason_concentration = 0.0

    # ---------------------------------------------------------
    # PROVIDER DISTRIBUTION
    # ---------------------------------------------------------

    provider_counts = Counter(
        event.get("provider")
        for event in failed_events
        if event.get("provider")
    )

    provider_distribution = {
        provider: round(
            count / failed_attempts,
            4
        )
        for provider, count
        in provider_counts.items()
    } if failed_attempts > 0 else {}

    # ---------------------------------------------------------
    # APPLICATION DISTRIBUTION
    # ---------------------------------------------------------

    application_counts = Counter(
        event.get("application_id")
        for event in failed_events
        if event.get("application_id")
    )

    application_distribution = {
        app: round(
            count / failed_attempts,
            4
        )
        for app, count
        in application_counts.items()
    } if failed_attempts > 0 else {}

    # ---------------------------------------------------------
    # FAILURE REASON DISTRIBUTION
    # ---------------------------------------------------------

    failure_reason_distribution = {
        reason: round(
            count / len(failure_reasons),
            4
        )
        for reason, count
        in reason_counts.items()
    } if failure_reasons else {}

    # ---------------------------------------------------------
    # FINAL FEATURE VECTOR
    # ---------------------------------------------------------

    return {
        "window_start": window_start,
        "window_end": window_end,

        "total_auth_attempts":
            total_auth_attempts,

        "failed_attempts":
            failed_attempts,

        "successful_attempts":
            successful_attempts,

        "unique_users":
            len(unique_users),

        "unique_failed_users":
            len(unique_failed_users),

        "lockout_count":
            lockout_count,

        "failure_rate":
            round(failure_rate, 4),

        "failure_velocity":
            round(failure_velocity, 4),

        "unique_applications":
            len(applications),

        "unique_devices":
            len(devices),

        "unique_ips":
            len(ips),

        "mfa_attempts":
            mfa_attempts,

        "mfa_failures":
            mfa_failure_count,

        "mfa_failure_rate":
            round(mfa_failure_rate, 4),

        "error_code_concentration":
            round(error_code_concentration, 4),

        "failure_reason_concentration":
            round(failure_reason_concentration, 4),

        "provider_distribution":
            provider_distribution,

        "application_distribution":
            application_distribution,

        "failure_reason_distribution":
            failure_reason_distribution
    }

features = aggregate_events(
    events,
    window_start="2026-08-23T09:00:00Z",
    window_end="2026-08-23T09:01:00Z"
)

# Print output
print(json.dumps(features, indent=4))

print(json.dumps(features, indent=4))

# Convert selected numerical features into ML vector
feature_vector = [[
    features["total_auth_attempts"],
    features["failed_attempts"],
    features["successful_attempts"],
    features["unique_users"],
    features["unique_failed_users"],
    features["lockout_count"],
    features["failure_rate"],
    features["failure_velocity"],
    features["unique_applications"],
    features["unique_devices"],
    features["unique_ips"],
    features["mfa_attempts"],
    features["mfa_failures"],
    features["mfa_failure_rate"],
    features["error_code_concentration"],
    features["failure_reason_concentration"]
]]

print("\nFeature Vector:")
print(feature_vector)

# Save output as JSON
output_file = "../data/aggregated_features.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(features, f, indent=4)

print(f"\nOutput saved to: {output_file}")