Placement Management System | Python Data Analysis
This project reads college placement records from a CSV file and generates reports for a placement team. It answers three questions:
- What percentage of students were placed?
- How do placement rates vary by work experience and MBA specialisation?
- How do academic scores compare across placement outcomes, and how strongly do they correlate with salary?
The current version focuses on analysis and reporting. To update the reports, edit the input CSV and run the script again.
Sample results
The supplied dataset is synthetic and intended for practice. These figures do not represent any college’s actual placement results.
Metric	Result
Students included after cleaning	247
Placed	154
Not placed	93
Placement rate	62.35%
Average annual salary among placed students	₹2,78,377
Median annual salary among placed students	₹2,70,248


The CSV contains 253 rows. The script removes 3 duplicate rows and excludes 3 more records with missing core academic scores. It calculates the placement rate using the remaining 247 students (154 ÷ 247 × 100).
Quick start
Install Python 3 and keep these files in the same folder:
File	Purpose
placement_analysis.py	Runs the analysis and exports reports
Placement_Data.csv	Contains the sample student records
Untitled.ipynb	Lets you explore the analysis in Jupyter


Open a terminal in that folder and run:
python -m pip install pandas numpy matplotlib
python placement_analysis.py
Pandas cleans and groups the records, NumPy calculates statistics, and Matplotlib draws the charts. If a chart window opens, close it to continue. When the script finishes, it prints the location of the output/ folder.

To use the notebook instead, install the same dependencies and run:
python -m pip install notebook
python -m notebook Untitled.ipynb
Run the cells in order.
Input format
Keep the original filename and column headers when using another dataset.
Columns	Meaning
student_id, gender	Student identifier and gender
ssc_p, hsc_p, degree_p, mba_p	Core academic percentages
hsc_s, degree_t	Higher secondary stream and degree type
workex	Prior work experience (Yes or No)
etest_p	Employability test percentage
specialisation	MBA specialisation
status	Placed or Not Placed
salary	Annual salary in rupees, blank for unplaced students


The script removes records with missing placement status or core academic scores. It leaves missing salaries blank so they do not count as zero earnings.
Generated reports
Each run writes the following files to output/ for the sample dataset. Running the script again replaces files with the same names.
Analysis	CSV report	Chart
Cleaned records	cleaned_placement_data.csv	—
Overall placement	placement_summary.csv	—
Salary distribution	—	salary_distribution.png
Work experience	work_experience_analysis.csv	placement_by_workex.png
MBA specialisation	specialisation_analysis.csv	placement_by_specialisation.png
Average scores by placement status	academic_analysis.csv	academic_scores_by_status.png
Academic scores and salary	academic_salary_correlation.csv	—


The terminal also shows missing values, duplicate counts, salary statistics and score percentiles. The correlation report uses placed students with complete comparison scores and positive salaries. A correlation alone cannot establish that higher marks cause higher salaries.
