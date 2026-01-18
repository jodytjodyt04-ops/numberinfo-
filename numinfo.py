#!/data/data/com.termux/files/usr/bin/python3

import os
import sys
import json
import requests
import phonenumbers
from phonenumbers import carrier, geocoder, timezone
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def print_banner():
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════╗
║          {Fore.YELLOW}NUMBER INFORMATION TOOL{Fore.CYAN}                ║
║    {Fore.GREEN}Phone Number Details & Lookup System{Fore.CYAN}         ║
╚══════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(banner)

def get_ip_info():
    try:
        response = requests.get('https://ipinfo.io/json', timeout=10)
        return response.json()
    except:
        return None

def format_number_info(number):
    info = {}
    
    try:
        # Parse the phone number
        parsed_number = phonenumbers.parse(number)
        
        # Basic validation
        is_valid = phonenumbers.is_valid_number(parsed_number)
        is_possible = phonenumbers.is_possible_number(parsed_number)
        
        # Get country
        country = geocoder.description_for_number(parsed_number, "en")
        
        # Get carrier
        try:
            carrier_name = carrier.name_for_number(parsed_number, "en")
        except:
            carrier_name = "Unknown"
            
        # Get timezone
        timezones = timezone.time_zones_for_number(parsed_number)
        
        # Format number in different formats
        national_format = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.NATIONAL)
        international_format = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        e164_format = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
        
        # Get country code
        country_code = parsed_number.country_code
        national_number = parsed_number.national_number
        
        # Get number type
        number_type = phonenumbers.number_type(parsed_number)
        type_mapping = {
            0: "FIXED_LINE",
            1: "MOBILE",
            2: "FIXED_LINE_OR_MOBILE",
            3: "TOLL_FREE",
            4: "PREMIUM_RATE",
            5: "SHARED_COST",
            6: "VOIP",
            7: "PERSONAL_NUMBER",
            8: "PAGER",
            9: "UAN",
            10: "VOICEMAIL",
            27: "UNKNOWN"
        }
        number_type_str = type_mapping.get(number_type, "UNKNOWN")
        
        info = {
            "raw_input": number,
            "is_valid": is_valid,
            "is_possible": is_possible,
            "country": country if country else "Unknown",
            "carrier": carrier_name if carrier_name else "Unknown",
            "timezones": list(timezones) if timezones else ["Unknown"],
            "national_format": national_format,
            "international_format": international_format,
            "e164_format": e164_format,
            "country_code": f"+{country_code}",
            "national_number": national_number,
            "number_type": number_type_str,
            "region_code": phonenumbers.region_code_for_number(parsed_number) or "Unknown"
        }
        
    except Exception as e:
        info = {
            "error": str(e),
            "raw_input": number
        }
    
    return info

def lookup_number_api(number):
    """Alternative API-based lookup (use sparingly)"""
    apis = [
        f"http://apilayer.net/api/validate?access_key=demo&number={number}",
        f"https://phonevalidation.abstractapi.com/v1/?api_key=demo&phone={number}"
    ]
    
    for api in apis:
        try:
            response = requests.get(api, timeout=10)
            if response.status_code == 200:
                return response.json()
        except:
            continue
    return None

def display_info(info):
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════{Style.RESET_ALL}")
    print(f"{Fore.CYAN}📱 NUMBER INFORMATION RESULTS:{Style.RESET_ALL}\n")
    
    if 'error' in info:
        print(f"{Fore.RED}Error: {info['error']}{Style.RESET_ALL}")
        return
    
    # Display basic info
    status_color = Fore.GREEN if info['is_valid'] else Fore.RED
    possible_color = Fore.GREEN if info['is_possible'] else Fore.RED
    
    print(f"{Fore.WHITE}Input Number:{Style.RESET_ALL} {Fore.YELLOW}{info['raw_input']}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Validation:{Style.RESET_ALL} {status_color}{'✓ VALID' if info['is_valid'] else '✗ INVALID'}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Possible:{Style.RESET_ALL} {possible_color}{'✓ POSSIBLE' if info['is_possible'] else '✗ IMPOSSIBLE'}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Number Type:{Style.RESET_ALL} {Fore.CYAN}{info['number_type']}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Country:{Style.RESET_ALL} {Fore.GREEN}{info['country']}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Region Code:{Style.RESET_ALL} {Fore.MAGENTA}{info['region_code']}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Carrier:{Style.RESET_ALL} {Fore.CYAN}{info['carrier']}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Timezone(s):{Style.RESET_ALL} {Fore.YELLOW}{', '.join(info['timezones'])}{Style.RESET_ALL}")
    
    print(f"\n{Fore.WHITE}Formats:{Style.RESET_ALL}")
    print(f"  {Fore.GREEN}National:{Style.RESET_ALL} {info['national_format']}")
    print(f"  {Fore.BLUE}International:{Style.RESET_ALL} {info['international_format']}")
    print(f"  {Fore.MAGENTA}E.164:{Style.RESET_ALL} {info['e164_format']}")
    
    print(f"\n{Fore.WHITE}Components:{Style.RESET_ALL}")
    print(f"  {Fore.CYAN}Country Code:{Style.RESET_ALL} {info['country_code']}")
    print(f"  {Fore.CYAN}National Number:{Style.RESET_ALL} {info['national_number']}")
    
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════{Style.RESET_ALL}")

def country_code_lookup():
    print(f"\n{Fore.CYAN}📞 Common Country Codes:{Style.RESET_ALL}\n")
    countries = [
        ("United States", "+1"),
        ("United Kingdom", "+44"),
        ("India", "+91"),
        ("China", "+86"),
        ("Japan", "+81"),
        ("Germany", "+49"),
        ("France", "+33"),
        ("Brazil", "+55"),
        ("Russia", "+7"),
        ("Canada", "+1"),
        ("Australia", "+61"),
        ("Pakistan", "+92"),
        ("Bangladesh", "+880"),
        ("Nigeria", "+234"),
        ("South Africa", "+27"),
        ("UAE", "+971"),
        ("Saudi Arabia", "+966")
    ]
    
    for i in range(0, len(countries), 2):
        country1, code1 = countries[i]
        if i+1 < len(countries):
            country2, code2 = countries[i+1]
            print(f"{Fore.GREEN}{code1:<6}{Style.RESET_ALL}{country1:<25}{Fore.GREEN}{code2:<6}{Style.RESET_ALL}{country2}")
        else:
            print(f"{Fore.GREEN}{code1:<6}{Style.RESET_ALL}{country1}")

def main_menu():
    clear_screen()
    print_banner()
    
    ip_info = get_ip_info()
    if ip_info:
        print(f"{Fore.GREEN}🌍 Your IP: {ip_info.get('ip', 'Unknown')}")
        print(f"{Fore.GREEN}📍 Your Location: {ip_info.get('city', 'Unknown')}, {ip_info.get('country', 'Unknown')}{Style.RESET_ALL}\n")
    
    while True:
        print(f"{Fore.CYAN}Menu Options:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[1]{Style.RESET_ALL} Lookup Phone Number")
        print(f"{Fore.YELLOW}[2]{Style.RESET_ALL} View Country Codes")
        print(f"{Fore.YELLOW}[3]{Style.RESET_ALL} Batch Number Check")
        print(f"{Fore.YELLOW}[4]{Style.RESET_ALL} Check Your IP Information")
        print(f"{Fore.YELLOW}[5]{Style.RESET_ALL} Exit")
        
        choice = input(f"\n{Fore.GREEN}Select option (1-5): {Style.RESET_ALL}").strip()
        
        if choice == '1':
            clear_screen()
            print_banner()
            number = input(f"{Fore.CYAN}Enter phone number (with country code): {Style.RESET_ALL}").strip()
            if number:
                print(f"\n{Fore.YELLOW}⏳ Processing...{Style.RESET_ALL}")
                info = format_number_info(number)
                display_info(info)
                input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            clear_screen()
            print_banner()
            
        elif choice == '2':
            clear_screen()
            print_banner()
            country_code_lookup()
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            clear_screen()
            print_banner()
            
        elif choice == '3':
            clear_screen()
            print_banner()
            print(f"{Fore.CYAN}Enter multiple numbers (separate by commas):{Style.RESET_ALL}")
            numbers_input = input(f"{Fore.GREEN}Numbers: {Style.RESET_ALL}").strip()
            numbers = [n.strip() for n in numbers_input.split(',') if n.strip()]
            
            for i, number in enumerate(numbers, 1):
                print(f"\n{Fore.YELLOW}─ Checking {i}/{len(numbers)} ─{Style.RESET_ALL}")
                info = format_number_info(number)
                display_info(info)
            
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            clear_screen()
            print_banner()
            
        elif choice == '4':
            clear_screen()
            print_banner()
            if ip_info:
                print(f"{Fore.CYAN}Your IP Information:{Style.RESET_ALL}\n")
                for key, value in ip_info.items():
                    print(f"{Fore.GREEN}{key}:{Style.RESET_ALL} {Fore.YELLOW}{value}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}Unable to fetch IP information{Style.RESET_ALL}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            clear_screen()
            print_banner()
            
        elif choice == '5':
            print(f"\n{Fore.GREEN}Thank you for using Number Info Tool!{Style.RESET_ALL}")
            sys.exit(0)
        else:
            print(f"{Fore.RED}Invalid choice! Please try again.{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.RED}Program terminated by user.{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
        sys.exit(1)