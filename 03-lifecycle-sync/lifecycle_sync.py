"""
Project 3: Lifecycle Sync - Working Script
Automate Service Tag entitlement lookups via Dell TechDirect API.
Handles batch processing (100 tags) and OAuth 2.0 token management.
"""

import json
import urllib.request
import urllib.parse
import time

class LifecycleSync:
    def __init__(self, client_id, client_secret):
        self.auth_url = "https://apigtwb2c.us.dell.com/auth/oauth/v2/token"
        self.api_url = "https://apigtwb2c.us.dell.com/api/asset/entitlements"
        self.client_id = client_id
        self.client_secret = client_secret
        self.token = None
        self.expiry = 0

    def get_token(self):
        """Acquires a new OAuth 2.0 token."""
        if self.token and time.time() < self.expiry - 300:
            return self.token

        print("[*] Requesting new OAuth token...")
        data = urllib.parse.urlencode({
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }).encode()

        req = urllib.request.Request(self.auth_url, data=data)
        try:
            with urllib.request.urlopen(req) as res:
                resp = json.loads(res.read())
                self.token = resp['access_token']
                self.expiry = time.time() + int(resp['expires_in'])
                return self.token
        except Exception as e:
            print(f"[-] Auth Error: {str(e)}")
            return None

    def fetch_entitlements(self, tags):
        """Fetches data for a list of tags (max 100)."""
        token = self.get_token()
        if not token: return None

        tag_str = ",".join(tags)
        url = f"{self.api_url}?servicetag={tag_str}"
        
        req = urllib.request.Request(url)
        req.add_header("Authorization", f"Bearer {token}")
        req.add_header("Accept", "application/json")

        try:
            with urllib.request.urlopen(req) as res:
                return json.loads(res.read())
        except Exception as e:
            print(f"[-] API Error: {str(e)}")
            return None

    def sync_batch(self, input_csv="ServiceTags.csv"):
        """Reads tags from CSV and processes in chunks of 100."""
        print(f"[*] Starting sync from {input_csv}...")
        
        tags = []
        try:
            with open(input_csv, 'r') as f:
                # Simple CSV parsing for restricted environments
                content = f.read().splitlines()
                for line in content:
                    # Clean whitespace and handle comma-separated values
                    row_tags = [t.strip() for t in line.split(',') if t.strip()]
                    tags.extend(row_tags)
        except FileNotFoundError:
            print(f"[-] Error: {input_csv} not found.")
            return None

        if not tags:
            print("[-] No Service Tags found in file.")
            return None

        print(f"[*] Processing {len(tags)} tags in chunks of 100...")
        chunks = [tags[i:i + 100] for i in range(0, len(tags), 100)]
        
        results = []
        for index, chunk in enumerate(chunks):
            print(f"  [>] Fetching chunk {index + 1}/{len(chunks)}...")
            data = self.fetch_entitlements(chunk)
            if data:
                results.append(data)
            
        print(f"[+] Sync complete. Processed {len(results)} responses.")
        return results

if __name__ == "__main__":
    # Example Initialization
    # syncer = LifecycleSync("ID", "SECRET")
    # syncer.sync_batch()
    print("Lifecycle Sync v1.0 ready.")
