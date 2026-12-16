# Credit risk analytics
[Analyst Builder loan default case](https://analystbuilder.com/projects/loan-default-risk-analysis-Vjfdl) • Horizon Financial Group

## Start on macOS
Open the extracted folder in VS Code. Install the recommended Python and Jupyter extensions. Use Python 3.10 or later. The private working copy includes both CSVs in data/raw. For a fresh GitHub clone, download borrower_profiles.csv and loan_applications.csv from the project resources into data/raw.

Run `bash setup.sh` in Terminal. Open notebooks/01_explore.ipynb and select the .venv Python environment. Use sql/check.sql against data/processed/loans.db and open data/processed/joined.csv in Excel.

## Baseline
601 loans from 500 borrowers. All profiles matched. 146 loans were marked default, or 24.29% of loans. The 239 current and 103 late loans still have uncertain final outcomes. The observed share is a snapshot.

## GitHub
The local Git repository already has its first commit. In VS Code use Publish Branch and choose a private GitHub repository. Alternatively, if GitHub CLI is installed, sign in with gh auth login and run bash publish.sh once. Only the committed files are pushed. Keep the working ZIP private because it includes raw records. Clear notebook outputs before committing changes.

## Analysis plan
Compare credit score bands, DTI, purpose, amounts and employment tenure. Report group sizes and uncertainty. Check repeated borrowers before statistical tests. Build an Excel PivotTable by score band using average default flag formatted as a percentage. Summarize limitations and findings in reports.
