import whois
from colorama import Fore, Style, init


init(autoreset=True)

def whois_lookup(domain):
		print(f"\n{Fore.CYAN}[*] Running WHOIS lookup for: {domain}{Style.RESET_ALL}")

		try:
			w = whois.whois(domain)

			print(f"{Fore.GREEN}[+] Domain:			{w.domain_name}")
			print(f"{Fore.GREEN}[+] Registrar:			{w.registrar}")
			print(f"{Fore.GREEN}[+] Creation Date:			{w.creation_date}")
			print(f"{Fore.GREEN}[+] Expiry Date:			{w.expiration_date}")
			print(f"{Fore.GREEN}[+] Name Servers:			{w.name_servers}")
			print(f"{Fore.GREEN}[+] Emails:			{w.emails}")

			return w

		except Exception as e:
				print(f"{Fore.RED}[-] WHOIS lookup failed: {e}")
				return None
