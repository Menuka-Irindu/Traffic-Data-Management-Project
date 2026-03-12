# Traffic Data Categorization and Histogram Project

This project processes daily traffic survey CSV files, prints categorized traffic statistics to the terminal, saves results to a text file, and displays a Tkinter-based histogram.

## Project Files

- `w2119880 ABCDE.py`: Main script for Tasks A-E (input validation, processing, terminal output, text output, histogram).
- `w2119880 DE.py`: Alternate script focused on histogram and multi-file interaction.
- `graphics.py`: Included graphics utility library.
- `traffic_data15062024.csv`, `traffic_data16062024.csv`, `traffic_data21062024.csv`: Example datasets.

## Features

- Date input validation (`DD`, `MM`, `YYYY`).
- CSV data loading by date-based filename.
- Traffic category and summary calculations.
- Terminal display of computed outcomes.
- Text file export of results (`results.txt`).
- Hourly histogram visualization for selected junctions.

## Requirements

- Python 3.8+
- Tkinter (usually included with standard Python installations)

No external Python packages are required.

## Setup

1. Clone or download the repository.
2. Open the project folder in a terminal.
3. (Optional) Create and activate a virtual environment.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Run

Run the main program:

```powershell
python "w2119880 ABCDE.py"
```

Or run the Task D/E version:

```powershell
python "w2119880 DE.py"
```

## Input and Output

- Program asks for survey date as day, month, and year.
- It loads a matching CSV file in the format: `traffic_dataDDMMYYYY.csv`.
- Outcomes are shown in the terminal.
- Outcomes are appended to `results.txt`.
- Histogram window opens for visual analysis.

## GitHub Push Checklist

1. Initialize repository:

```powershell
git init
```

2. Add files:

```powershell
git add .
```

3. Create first commit:

```powershell
git commit -m "Initial commit: traffic data categorization project"
```

4. Create an empty GitHub repository, then connect and push:

```powershell
git remote add origin <YOUR_GITHUB_REPO_URL>
git branch -M main
git push -u origin main
```

## Notes

- If a CSV file for the entered date is missing, the script prints an error and lets you try again.
- Ensure CSV headers match the script expectations.
- This repository includes a third-party `graphics.py` file. See `THIRD_PARTY_NOTICES.md` for attribution and license notes.
