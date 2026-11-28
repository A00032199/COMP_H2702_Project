
def project1():
    
        import json
        import sys
        import os
        

        CONFIG_FILE = "ranges_data.json"

        def get_confidence_rating(score):
            
            #Reads an input score, matches it against ranges_data.json boundaries,
            #and returns the corresponding rating string.
            
            # 1. Load ranges from config file or fallback to internal defaults if missing
            if not os.path.exists(CONFIG_FILE):
                ranges = [
                    [0, 0, "Clean"],
                    [1, 24, "Low Risk"],
                    [25, 79, "Medium Risk"],
                    [80, 100, "High Risk"]
                ]
            else:
                try:
                    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                        ranges = json.load(f)
                except Exception:
                    return "Error: Broken Config File"

            # 2. Sanitize and validate numeric input type
            try:
                score_num = int(score)
            except (ValueError, TypeError):
                return "Error: Invalid Numeric Input"

            # 3. Find matching interval and return classification label
            for min_val, max_val, label in ranges:
                if min_val <= score_num <= max_val:
                    return label
                    
            return "Error: Score Out Of Bounds"


    # Open and read the JSON reputation data file
        try:
           with open("mock_reputation_data.json", "r", encoding="utf-8") as content:
            reputation_data = json.load(content)
    #  Handle potential file errors gracefully
        except FileNotFoundError:
          print("ERROR: mock_reputation_data.json was not found.")
          sys.exit(1)

        except PermissionError:
          print("ERROR: Permission denied when opening mock_reputation_data.json.")
          sys.exit(1)

        except json.JSONDecodeError as error:
          print(f"ERROR: Invalid JSON format in mock_reputation_data.json: {error}")
          sys.exit(1)

        except OSError as error:
          print(f"ERROR: Could not read mock_reputation_data.json: {error}")
          sys.exit(1)


        # Open and read the suspicious IP addresses file
        try:
          with open("suspicious_ips.txt", "r", encoding="utf-8") as ipaddresses:
            suspicious_ips = [
                line.strip()
                for line in ipaddresses
                if line.strip()
            ]
        # Handle potential file errors gracefully
        except FileNotFoundError:
          print("ERROR: suspicious_ips.txt was not found.")
          sys.exit(1)

        except PermissionError:
          print("ERROR: Permission denied when opening suspicious_ips.txt.")
          sys.exit(1)

        except OSError as error:
          print(f"ERROR: Could not read suspicious_ips.txt: {error}")
          sys.exit(1)


        # Check suspicious IP addresses against reputation data
        for ip in suspicious_ips:
          if ip in reputation_data:
             details = reputation_data[ip]
            #
             score = details.get("abuseConfidenceScore")
             country_code = details.get("countryCode", "Unknown")
             total_reports = details.get("totalReports", 0)

             # Validate the confidence score
             if not  0 <= score <= 100:
                rating = "Invalid Score"
             else:
                rating = get_confidence_rating(score)
        #   print the results to the console and save to a report file
             print(f"IP Address: {ip}")
             print(f"Abuse Confidence Score: {score}%")
             print(f"Confidence Rating: {rating}")
             print(f"Country Code: {country_code}")
             print(f"Total Reports: {total_reports}")
             print("-" * 40)
             
             report_file = "reputation_report.txt"
             
             try:
                 with open(report_file, "a", encoding="utf-8") as output:
                    output.write(f"IP Address: {ip}\n")
                    output.write(f"Abuse Confidence Score: {score}%\n")
                    output.write(f"Confidence Rating: {rating}\n")
                    output.write(f"Country Code: {country_code}\n")
                    output.write(f"Total Reports: {total_reports}\n")
                    output.write("-" * 40 + "\n") 
        # Handle potential file write errors gracefully
             except PermissionError:
                print(f"ERROR: Permission denied when writing {report_file}.")
                sys.exit(1)
             except OSError as error:
                print(f"ERROR: Could not write {report_file}: {error}")
                sys.exit(1)
 

            
          else:
               print(f"IP Address: {ip} - Not found in reputation data")
    
          print(f"Report successfully saved to {report_file}")
          print(f"IPs checked: {len(suspicious_ips)}")








def project3():
    
        import json
        import os

        CONFIG_FILE = "ranges_data.json"

        # use a default set of ranges if the config file is missing or corrupted
        DEFAULT_RANGES = [
            [0, 0, "Clean"],
            [1, 24, "Low Risk"],
            [25, 79, "Medium Risk"],
            [80, 100, "High Risk"]
        ]

        def load_ranges():
            # Loads ranges from the file or falls back to the defaults.
            if os.path.exists(CONFIG_FILE):
                try:
                    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                        return json.load(f)
                except Exception:
                    print(" Configuration file corrupted. Using defaults.")
            return [list(r) for r in DEFAULT_RANGES]

        def save_ranges(ranges):
            #Saves the array structure directly into an external JSON file."""
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(ranges, f, indent=4)
            print(f" Ranges successfully saved to '{CONFIG_FILE}'.")
    
        def display_ranges(ranges):
            print("\n--- Active Bracket Thresholds ---")
            for min_val, max_val, label in ranges:
                print(f"• {label}: {min_val} to {max_val}")

        def modify_ranges(ranges):
            print("\n--- Change Range Configurations ---")
            print("System rules: Ranges will automatically link sequentially from 0 to 100.")
            
            new_ranges = []
            current_min = 0
            total_ranges = len(ranges)
            
            for i, item in enumerate(ranges):
                label = item[2] # Extract label from position 2
                print(f"\nModifying boundaries for: **{label}**")
                print(f"Minimum bound locked at: {current_min}")

                remaining_categories = (total_ranges -1) - i
                max_allowed = 100 - remaining_categories
                
                if i == len(ranges) - 1:
                    current_max = 100
                    print("Maximum bound locked at: 100 (Final Category)")
                else:
                    while True:
                        try:
                            current_max = int(input(f"Enter maximum bound for {label} (>= {current_min}-{max_allowed}): "))
                            if current_max >= current_min <=max_allowed:
                                break
                            print(f"Error: Max must be greater than or equal to {current_min}.")
                        except ValueError:
                            print("Error: Input must be a valid whole number integer.")
                            
                new_ranges.append([current_min, current_max, label])
                current_min = current_max + 1
                
            save_ranges(new_ranges)

        def main():
            while True:
                ranges = load_ranges()
                print("\n===== RANGE CONFIGURATION INTERFACE =====")
                print("1. View Active Confidence Score Ranged")
                print("2. Modify Confidence Range Boundaries")
                print("3. Exit Setup")
                
                choice = input("Choose an option (1-3): ").strip()
                if choice == "1":
                    display_ranges(ranges)
                elif choice == "2":
                    modify_ranges(ranges)
                elif choice == "3":
                    print("Closing setup dashboard.")
                    break
                else:
                    print("Invalid input. Select 1, 2, or 3.")

        if __name__ == "__main__":
            main()


def project4():

        import os
        import json
        import urllib.error
        import urllib.parse
        import urllib.request

        class AbuseIPDBWrapper:
            # THis is a basic API wrapper for the AbuseIPDB v2 API.
            BASE_URL = "https://api.abuseipdb.com/api/v2"
            

            def __init__(self, api_key: str):
                #Initializes the wrapper with the required API key.
                if not api_key:
                    raise ValueError("An API key must be provided to use this wrapper.")
                    
                self.api_key = api_key
                self.headers = {
                    "Key": self.api_key,
                    "Accept": "application/json"
                }

            def check_ip(self, ip_address: str, max_age_days: int = 30) -> dict:
                
                #Checks a single IP address for reported abusive behavior.
                
                endpoint = f"{self.BASE_URL}/check"
                params = {
                    "ipAddress": ip_address,
                    "maxAgeDays": max_age_days
                }
                
                url = f"{endpoint}?{urllib.parse.urlencode(params)}"
                request = urllib.request.Request(url, headers=self.headers)
                with urllib.request.urlopen(request) as response:
                    return json.loads(response.read().decode("utf-8")).get("data", {})

        # ==========================================
        # FILE READ & BULK RUN EXECUTION
        # ==========================================
        if __name__ == "__main__":
            # 1. Verify API Key
            MY_API_KEY = os.getenv("ABUSEIPDB_API_KEY")
            if not MY_API_KEY:
                print("Error: The 'ABUSEIPDB_API_KEY' environment variable is not set.")
                exit(1)
                
            client = AbuseIPDBWrapper(api_key=MY_API_KEY)
            
            # 2. Check if the target file exists
            input_file = "approved_live_test_ips.txt"
            if not os.path.exists(input_file):
                print(f"Error: Target file '{input_file}' not found.")
                print("Please create an 'approved_live_test_ips.txt' file in this folder with one IP per line.")
                exit(1)
                
            # 3. Read and process each IP address
            print(f"Reading target addresses from {input_file}...\n")
            
            with open(input_file, "r") as file:
                for line in file:
                    # Clean whitespaces and newlines from the line
                    ip = line.strip()
                    
                    # Skip empty lines
                    if not ip:
                        continue
                        
                    print(f"Checking IP: {ip}")
                    print("-" * 30)
                    
                    try:
                        ip_data = client.check_ip(ip_address=ip, max_age_days=90)
                        
                        print(f"Abuse Score:       {ip_data.get('abuseConfidenceScore')}%")
                        print(f"Total Reports:     {ip_data.get('totalReports')}")
                        print(f"Country Code:      {ip_data.get('countryCode')}")
                        print(f"Domain Name:       {ip_data.get('domain', 'N/A')}")
                        
                    except urllib.error.HTTPError as e:
                        print(f"API Error processing {ip}: {e}")
                    except Exception as e:
                        print(f"Unexpected error processing {ip}: {e}")
                        
                    print("=" * 30 + "\n")









def display_menu():

    
    
    print("\n=== MAIN MENU ===")
    print("1. Check suspicious IP addresses against reputation data")
    print("2. Adjust the confidence score ranges")
    print("3. Check live IP addresses against AbuseIPDB API")
    print("4. Exit")

def main():

    import sys

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-4): ").strip()
        
        match choice:
            case "1":
                project1()
            case "2":
                project3()
            case "3":
                project4()
            case "4":
                print("\nExiting program. Goodbye!")
                sys.exit()
            case _:
                print("\n[Invalid Choice] Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()            
                