import asyncio
import aiohttp
import re
import json
import hashlib
import sys
import time
from datetime import datetime
from tqdm import tqdm


R = '\033[91m'  # red
G = '\033[92m'  # green
Y = '\033[93m'  # yellow
B = '\033[94m'  # blue
C = '\033[96m'  # blue sky
W = '\033[0m'   # white

class TifaSpider:
    def __init__(self, target_url, wordlist_path, threads=50, recursion=1):
        self.target_url = target_url.rstrip('/')
        self.wordlist_path = wordlist_path
        self.threads = threads
        self.max_recursion = recursion
        self.results = []
        self.scanned_urls = set()
        self.wildcard_signatures = set()
        self.patterns = {
            "API_Key": r"(?:key|api|token|secret|auth|access)(?:_|-)?(?:key|token|id)?[\s=:\"']+[A-Za-z0-9_\-\.]{16,}",
            "Email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
            "IP_Address": r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b",
        }

    @staticmethod
    def show_banner():
        
        spider_art = f"""{R}
           (
            )
           (
     /\  .-"-.  /\\
    // \/  _  \/ \\
    \\   \/ \/   //
     \__  |_|  __/
      /          \\
     /_ ^  _  ^ _\\
      \\ \____/ //
    {W}"""
        print(spider_art)
        print(f"{R}{' ' * 7}BY TIFA github https://github.com/Tifa400{W}")
        print("-" * 30)
        
        
        print(f"{R}Initializing Spider...{W}")
        for _ in tqdm(range(30), desc="Loading", bar_format="{l_bar}%s{bar}%s{r_bar}" % (R, W)):
            time.sleep(0.1) 
        print("\n")

    async def get_wildcard_fingerprint(self, session):
        random_url = f"{self.target_url}/wildcard_{int(time.time())}"
        try:
            async with session.get(random_url, timeout=10) as resp:
                if resp.status == 200:
                    text = await resp.text()
                    self.wildcard_signatures.add(hashlib.md5(text.encode()).hexdigest())
                    return True
        except: pass
        return False

    async def check_url(self, session, base_url, word, pbar, depth):
        target = f"{base_url}/{word}"
        if target in self.scanned_urls: return
        self.scanned_urls.add(target)
        try:
            async with session.get(target, allow_redirects=False, timeout=10) as response:
                pbar.update(1)
                if response.status == 200:
                    text = await response.text()
                    if hashlib.md5(text.encode()).hexdigest() in self.wildcard_signatures: return
                    tqdm.write(f"{G}[200]{W} {target}")
                    if "." not in word and depth < self.max_recursion:
                        await self.scan_dir(session, target, pbar, depth + 1)
                elif response.status in [301, 302]:
                    tqdm.write(f"{Y}[{response.status}]{W} {target}")
        except: pass

    async def scan_dir(self, session, url, pbar, depth):
        try:
            with open(self.wordlist_path, 'r', errors='ignore') as f:
                words = [line.strip() for line in f if line.strip()]
            tasks = [self.check_url(session, url, word, pbar, depth) for word in words]
            await asyncio.gather(*tasks)
        except FileNotFoundError:
            print(f"{R}[!] Error: Wordlist file not found.{W}")
            sys.exit()

    async def start(self):
        connector = aiohttp.TCPConnector(limit=self.threads)
        async with aiohttp.ClientSession(connector=connector) as session:
            await self.get_wildcard_fingerprint(session)
            with open(self.wordlist_path, 'r', errors='ignore') as f:
                word_count = sum(1 for line in f if line.strip())
            pbar = tqdm(total=word_count, desc="Spidering", unit="req", colour="red")
            await self.scan_dir(session, self.target_url, pbar, 0)
            pbar.close()
        print(f"\n{G}[+] Scan Complete for {self.target_url}{W}")

if __name__ == "__main__":
    TifaSpider.show_banner()
    
    
    try:
        target = input(f"{C}Enter Target URL (e.g. http://example.com): {W}").strip()
        wordlist = input(f"{C}Enter Wordlist Path: {W}").strip()
        threads_in = input(f"{C}Threads (Default 50): {W}").strip() or "50"
        recursion_in = input(f"{C}Recursion Depth (Default 1): {W}").strip() or "1"
        
        scanner = TifaSpider(target, wordlist, int(threads_in), int(recursion_in))
        asyncio.run(scanner.start())
    except KeyboardInterrupt:
        print(f"\n{R}[!] Stopped by Spider Tifa.{W}")
    except Exception as e:
        print(f"\n{R}[!] Error: {e}{W}")