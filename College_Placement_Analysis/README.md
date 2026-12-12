# College Placement Data Analysis

## Important dataset note
`Placement_Data.csv` is a **synthetic practice dataset** generated for this beginner project. It is not real student data and must not be presented as official college placement statistics.

It contains 250 generated student records plus 3 intentional duplicate rows for cleaning practice. A few fields contain missing values intentionally. Salary is populated for placed students and missing for unplaced students.

## Columns
- student_id: synthetic student identifier
- gender: gender category
- ssc_p: secondary school percentage
- hsc_p: higher secondary percentage
- hsc_s: higher-secondary stream
- degree_p: degree percentage
- degree_t: degree type
- workex: work experience (Yes/No)
- etest_p: employability test percentage
- specialisation: MBA specialisation
- mba_p: MBA percentage
- status: Placed / Not Placed
- salary: annual salary in rupees for placed students (synthetic)

## Run
Install libraries:
    pip install pandas numpy matplotlib

Place `Placement_Data.csv` and `placement_analysis.py` in the same folder, then run:
    python placement_analysis.py

Outputs are saved to `output/`.
