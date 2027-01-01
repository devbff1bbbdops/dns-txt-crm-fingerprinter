#!/usr/bin/env python3
"""Match raw DNS TXT verification strings against common B2B SaaS signatures."""
import sys

SIGNATURES = {
    "HubSpot": ("hubspot-developer-verification", "hs-domain-verification"),
    "Salesforce": ("salesforce", "pardot"),
    "Klaviyo": ("klaviyo-site-verification",),
    "Postmark": ("postmark",),
    "SendGrid": ("sendgrid",),
    "Stripe": ("stripe-verification",),
    "Google Workspace": ("google-site-verification",),
    "Atlassian": ("atlassian-domain-verification",),
    "Notion": ("notion-domain-verification",),
    "Zendesk": ("zendeskverification",),
}

def detect(txt_blob: str) -> list[str]:
    low = txt_blob.lower()
    return [name for name, pats in SIGNATURES.items() if any(p in low for p in pats)]

if __name__ == "__main__":
    blob = sys.stdin.read() if not sys.argv[1:] else " ".join(sys.argv[1:])
    print(", ".join(detect(blob)) or "No known signatures matched")
