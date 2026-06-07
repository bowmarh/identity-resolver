import asyncio
import httpx
from pydantic import BaseModel, EmailStr
from typing import Optional, List

# 1. The Core Data Model
class TargetProfile(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    location: Optional[str] = None
    email: Optional[EmailStr] = None
    mobile: Optional[str] = None
    known_usernames: List[str] = []
    discovered_accounts: List[dict] = []

# 2. The Username Search Function
async def check_username(username: str):
    print(f"\n--- Starting search for username: '{username}' ---")
    
    # A small sample of targets to test with
    sites = {
        "GitHub": f"https://api.github.com/users/{username}",
        "DevTo": f"https://dev.to/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}/"
    }
    
    found_accounts = []
    
    # Fire off the requests asynchronously (all at once)
    async with httpx.AsyncClient() as client:
        for site_name, url in sites.items():
            try:
                response = await client.get(url, timeout=5.0)
                if response.status_code == 200:
                    print(f"[+] Found on {site_name}: {url}")
                    found_accounts.append({"platform": site_name, "url": url})
                else:
                    print(f"[-] Not found on {site_name}")
            except httpx.RequestError:
                print(f"[-] Connection failed for {site_name}")
                
    return found_accounts

# 3. Test Script (This runs automatically when you execute the file)
if __name__ == "__main__":
    # We use asyncio.run to kickstart our asynchronous search function
    asyncio.run(check_username("google"))
