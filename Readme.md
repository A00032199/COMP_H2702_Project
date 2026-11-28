# [IP Reputation Investigation]

## Scenario
[Build an IP-reputation workflow that processes a supplied IP list, produces reproducible reputation
analysis, and demonstrates a safe live API request.]
[My solution is based on the knowledge and practical skills gained during class work, with a particular focus on the Week 6 lab exercises. I initially found this week's material quite challenging however completing the task helped me develop a better understanding of Python programming, JSON data handling, exception handling and API integration]
## Repository Contents & Input Files
* `[project_final.py]` – This is the final Python script that executes the program.
* '[mock_reputation_data.csv]' - synthetic API-like reputation records for reproducible marking.
* '[ranges_data.json]' – [synthetic API-like reputation data for the same IPs. This makes the main project reproducible]
* '[Readme.md]' - This is the file project overview.
* '[approved_live_test_ips]' - approved public DNS resolver IPs for testing a live AbuseIPDB CHECK request only. 
* '[suspicious_ips]' -  synthetic documentation-range IPs for the main batch analysis; do not scan or contact them.
* `[reputation_report.txt]` – Lists the third-party Python dependencies required to run the project.
## Setup & Dependencies
This project was built using **Python 3** (e.g., Python 3.10+). 

### Required Packages


I only used standard built-in Python libraries like `json`, `sys`, urllib,or `os`, My project uses Python's standard library only.

### Installation
1. Clone this repository or download the source files to a single folder on your local machine.
2. Open a terminal or command prompt and navigate to the project's root folder:
   ```bash
   cd path/to/project-folder
   ```


## How to Run the Project
1. Ensure the input file (`[mock_reputation_data.csv]`, '[suspicious_ips.txt]'[ranges_data.json]', '[approved_live_test_ips]') is placed in the same directory as `[project_final.py]`.
2. Run the main script from your terminal:
   ```bash
   python project_final.py
   ```
3. **Expected Output:** [The first part of the task involved developing a Python programme to read data from two files: `suspicious_ips.txt` and `mock_reputationaldata.json`.]

[The programme processes each IP address contained in the text file and checks it against the reputation data stored in the JSON file. For each IP address queried, the programme outputs the following information:]
[]
[- IP address queried.]
[- Abuse Confidence Score.]
[- Confidence Rating.]
[- Country code.]
[- Total number of reports.]
[]
[I created a separate JSON configuration file containing the confidence score ranges. The Python programme reads these values from the JSON file and uses them to determine the appropriate confidence rating. This approach makes the programme more flexible because the scoring ranges can be modified independently of the main Python code.]
[]
[I also retained the original hard-coded confidence ranges as a fallback option. This means that if the JSON configuration file is unavailable or cannot be accessed, the programme can still use the default values rather than failing completely.]
[The results are displayed on screen and are also written to a text file called `results.txt`. This provides a permanent record of the investigation results, allowing them to be reviewed without having to run the programme again.]
[The second module allows the user to modify the confidence score ranges used by the IP reputation programme.]
[The solution uses a menu-based interface with three options:]
[]
[1. Display the currently active confidence ratings.]
[2. Modify the confidence score ranges.]
[3. Exit the programme.]
[3. Checking Live IP Addresses Using the AbuseIPDB API]
[]
[The final module checks a number of IP addresses contained in the `approved_live_test_ips.txt` file against the live AbuseIPDB online database.]
[]
[Unlike the first module, which uses locally stored mock reputation data, this module retrieves reputation information from an external source using the AbuseIPDB API.]
[In this case, the Python programme sends requests to the AbuseIPDB API, providing the IP addresses that need to be checked.]

[The API wrapper simplifies this process by handling the communication with the external service. It helps separate the API request functionality from the main programme, making the code easier to read, reuse and maintain.]

[The returned information is then processed by the programme, and the results are displayed on screen.]
