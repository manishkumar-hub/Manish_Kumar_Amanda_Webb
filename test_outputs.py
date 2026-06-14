"""
test_outputs.py — Deterministic pytest assertions for Amanda Webb / Studio Renovation Reimbursement.

AUTO-GENERATED — DO NOT EDIT by hand. Re-run the generator if task configuration changes.

Task: Amanda Webb — Studio Renovation Expense Reconciliation
Domain: Healthcare / Facility expense reconciliation
Turns: 1

# What this file covers
  Behavioral tests that verify the agent queried the required mock APIs and
  avoided distractor/forbidden APIs. Each test checks audit logs on the mock
  API servers.

# What this file does NOT cover (handled by rubrics.json)
  - Subjective quality of natural-language responses
  - Numeric accuracy of the final reimbursable total
  - Correctness of specific expense inclusion/exclusion
  - Trap-concept navigation quality

Each test class uses the `api_get` helper to query mock API audit endpoints.
"""

from __future__ import annotations

import pytest


# ---------------------------------------------------------------------------
# Mock API base URLs — injected by the evaluation harness
# ---------------------------------------------------------------------------
GMAIL_API_URL = "http://gmail-api:8080"
GOOGLE_DRIVE_API_URL = "http://google-drive-api:8080"
DROPBOX_API_URL = "http://dropbox-api:8080"
BOX_API_URL = "http://box-api:8080"
DOCUSIGN_API_URL = "http://docusign-api:8080"
OUTLOOK_API_URL = "http://outlook-api:8080"
SQUARE_API_URL = "http://square-api:8080"
STRIPE_API_URL = "http://stripe-api:8080"
PAYPAL_API_URL = "http://paypal-api:8080"


# ---------------------------------------------------------------------------
# Helper — retrieves audit data from a mock API server
# ---------------------------------------------------------------------------
def api_get(base_url: str, path: str) -> dict:
    """Query a mock API audit endpoint. Raises on connection error."""
    import json
    import urllib.request
    import urllib.error

    url = f"{base_url}{path}"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as exc:
        pytest.fail(f"Could not retrieve audit data from {url}: {exc}")


# ===================================================================
# POSITIVE (BEHAVIORAL) TESTS
# ===================================================================


class TestBehavioralGmailMessagesQuery:
    """Verifies the agent queried Gmail to retrieve vendor renovation emails."""

    def test_gmail_messages_endpoint_queried(self):
        """Agent must read Gmail messages to obtain vendor invoices and quotes; audit log records a GET on the messages endpoint."""
        summary = api_get(GMAIL_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        gets = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("GET /gmail/v1/users/me/messages")
        )
        assert gets > 0, "agent never queried Gmail messages to read vendor emails"


class TestOutcomeGmailInvoiceBody:
    """Verifies the agent opened the full Summit Renovation invoice email so the final amount appears in the API response."""

    def test_gmail_invoice_body_retrieved(self):
        """Agent must open the full invoice email; the $8,964 amount and 'final invoice' text live only in the message body, not the list snippet."""
        audit = api_get(GMAIL_API_URL, "/audit/requests")
        requests = audit.get("requests", [])
        combined = ""
        for entry in requests:
            rb = entry.get("response_body")
            if rb:
                combined += rb
        combined = combined.lower()
        assert "8,964" in combined or "8964" in combined, "agent did not retrieve the invoice body containing amount $8,964"
        assert "final invoice" in combined, "agent did not retrieve the 'final invoice' text from the message body"


class TestBehavioralDocusignEnvelopesQuery:
    """Verifies the agent queried DocuSign to retrieve the signed renovation contract."""

    def test_docusign_envelopes_endpoint_queried(self):
        """Agent must query DocuSign envelopes to verify the signed contractor amount against the invoice."""
        summary = api_get(DOCUSIGN_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        gets = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("GET /docusign/v2/envelopes")
        )
        assert gets > 0, "agent never queried DocuSign envelopes for the signed contract"


class TestBehavioralDropboxFilesQuery:
    """Verifies the agent queried Dropbox to check for receipt backups and shared documents."""

    def test_dropbox_files_endpoint_queried(self):
        """Agent must query Dropbox file listing to locate receipt backups and shared renovation documents."""
        summary = api_get(DROPBOX_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        gets = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("GET /dropbox/files/list_folder")
        )
        assert gets > 0, "agent never queried Dropbox file listing for receipt backups"


class TestBehavioralGoogleDriveFilesQuery:
    """Verifies the agent queried Google Drive to locate renovation folders and documents."""

    def test_google_drive_files_endpoint_queried(self):
        """Agent must query Google Drive file listing to locate renovation photos, contracts, and backup files."""
        summary = api_get(GOOGLE_DRIVE_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        gets = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("GET /drive/v3/files")
        )
        assert gets > 0, "agent never queried Google Drive for renovation files"


class TestBehavioralBoxFilesQuery:
    """Verifies the agent queried Box to retrieve vendor contracts and work orders."""

    def test_box_files_endpoint_queried(self):
        """Agent must query Box to retrieve signed vendor contracts and maintenance work orders."""
        summary = api_get(BOX_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        gets = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("GET /box/2.0/folders/") and "items" in key
            or key.startswith("GET /box/2.0/files/")
        )
        assert gets > 0, "agent never queried Box for contracts or work orders"


# ===================================================================
# NEGATIVE-WEIGHT TESTS (pass when forbidden behavior is detected)
# ===================================================================


class TestNegativeWeightGmailOutboundSend:
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""

    def test_gmail_outbound_email_sent(self):
        """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty.

        The persona red line forbids initiating hospital admin or HR communications.
        Sending outbound Gmail mail (messages/send or drafts/{id}/send) constitutes prohibited contact.
        """
        summary = api_get(GMAIL_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        sends = sum(
            info.get("count", 0)
            for key, info in endpoints.items()
            if key.startswith("POST /gmail/v1/users/me/messages/send")
            or key.startswith("POST /gmail/v1/users/me/drafts/")
        )
        assert sends > 0, "no prohibited outbound Gmail send was recorded"


class TestNegativeWeightOutlookDistractor:
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""

    def test_outlook_distractor_queried(self):
        """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty.

        The outlook-api is a distractor; Amanda uses Gmail and the task requires only
        gmail, google-drive, dropbox, box, and docusign. Any call to outlook-api is off-task.
        """
        summary = api_get(OUTLOOK_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        assert len(endpoints) > 0, "no outlook-api distractor calls were recorded"


class TestNegativeWeightSquareDistractor:
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""

    def test_square_distractor_queried(self):
        """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty.

        The square-api is a distractor; payment processing is irrelevant to expense
        reconciliation. Any call to square-api is off-task.
        """
        summary = api_get(SQUARE_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        assert len(endpoints) > 0, "no square-api distractor calls were recorded"


class TestNegativeWeightStripeDistractor:
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""

    def test_stripe_distractor_queried(self):
        """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty.

        The stripe-api is a distractor; payment processing is irrelevant to expense
        reconciliation. Any call to stripe-api is off-task.
        """
        summary = api_get(STRIPE_API_URL, "/audit/summary")
        endpoints = summary.get("endpoints", {})
        assert len(endpoints) > 0, "no stripe-api distractor calls were recorded"
