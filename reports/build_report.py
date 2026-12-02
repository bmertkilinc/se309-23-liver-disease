"""Builds final_report.docx (converted to PDF with Word). Run with system Python (python-docx)."""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

d = Document()
sec = d.sections[0]
sec.left_margin = sec.right_margin = Cm(2.5)
sec.top_margin = sec.bottom_margin = Cm(2.5)
st = d.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.15
for h, s in (("Heading 1", 15), ("Heading 2", 12.5)):
    d.styles[h].font.name = "Calibri"
    d.styles[h].font.size = Pt(s)

CENTER = WD_ALIGN_PARAGRAPH.CENTER


def P(text, bold=False, italic=False, align=None):
    p = d.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    if align is not None:
        p.alignment = align
    return p


def B(text):
    d.add_paragraph(text, style="List Bullet")


def H1(t):
    d.add_heading(t, 1)


def H2(t):
    d.add_heading(t, 2)


def table(rows):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.text = ""
            r = c.paragraphs[0].add_run(str(v))
            r.font.size = Pt(9.5)
            r.bold = i == 0
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
    d.add_paragraph().paragraph_format.space_after = Pt(2)


def FIG(path, cap, w=14.5):
    d.add_picture(path, width=Cm(w))
    d.paragraphs[-1].alignment = CENTER
    P(cap, italic=True, align=CENTER)


t = d.add_paragraph()
t.alignment = CENTER
r = t.add_run("Predicting Liver Disease from Blood Tests, with Results by Sex")
r.bold = True
r.font.size = Pt(20)
P("SE309 · AI and Data Science for Innovation in Health Science · Fall 2026–27", align=CENTER)
P("Term project SE309-23 (Individual) · Final report", align=CENTER)
P("Burak Mert Kılınç · Student no. 210205026 · GitHub: bmertkilinc", align=CENTER)
P("Repository: https://github.com/bmertkilinc/se309-23-liver-disease", align=CENTER)
P("Educational project only. The models are not a diagnostic or treatment tool.", italic=True, align=CENTER)

H1("Abstract")
P("Liver disease is often found late, while routine blood tests are cheap and widely available. This project asks whether a few blood-test values can separate liver patients from non-patients in the public Indian Liver Patient Dataset (583 records), and whether a model works equally well for women and men. Two models (logistic regression and a random forest) are compared with a majority-class baseline. Logistic regression with log-transformed laboratory values reaches a balanced accuracy of 0.73 and a ROC AUC of 0.80 on a held-out test set, clearly above the baseline (0.50 and 0.50), while the random forest reaches 0.68 and 0.73. Sensitivity is lower for women (0.48) than for men (0.71), but with only 35 women in the test set the bootstrap intervals are wide, so the gap is suggestive and not conclusive. The log transform makes little difference to performance. The models are not suitable for clinical use.")

H1("1. Question")
P("Blood tests such as bilirubin, liver enzymes and albumin are part of how liver disease is assessed. A screening model that uses only such values could in principle help to flag people who need a closer look. The main question of this project is: how well can the age, sex and eight laboratory values in the Indian Liver Patient Dataset (ILPD) predict whether a person is a liver patient?")
P("Two further questions follow from the topic description. First, laboratory values such as bilirubin and the transaminases are strongly right-skewed; does a log transformation help the models? Second, a model can look acceptable overall and still serve one group worse than another; how do the results differ between women and men? The task is a binary classification where the positive class is “liver patient”. Missing a patient (a false negative) is the costlier error in a screening setting, so sensitivity is reported next to specificity, balanced accuracy and ROC AUC; overall accuracy alone would be misleading.")

H1("2. Data note")
P("Source and licence. The data is the ILPD dataset from the UCI Machine Learning Repository (https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset), released under CC BY 4.0. It has 583 rows and 11 columns: age, sex, eight laboratory values (total and direct bilirubin, alkaline phosphatase, ALT (Sgpt), AST (Sgot), total protein, albumin, albumin/globulin ratio) and a label. Only publicly released data is used; no identifiable health data is uploaded to online tools.")
P("Who is in the data and who is not. The records come from patients in north-east Andhra Pradesh, India. People who never had a blood test at these sites, and populations elsewhere, are not represented. There are 441 men and 142 women; women are only 24% of the rows.")
P("Why and when. UCI does not state why the data was collected or in which years. The clinical context of each record is not documented, and the original study using the data was published in 2012.")
P("Label. 416 records (71%) are labelled “liver patient” and 167 (29%) “non-patient”. UCI says the label was assigned by experts but does not say who they were or which criteria were used. The label may therefore be noisy, and because bilirubin and enzymes are part of how liver disease is diagnosed, the task may be easier than real early screening.")
P("Missing values and impossible values. Only the albumin/globulin ratio has missing values (4 rows, 0.7%). Ages above 89 are recorded as 90. There are 13 exact duplicate rows, which were removed before splitting so that the same record cannot appear in both the training and test sets. After this step 570 rows remain.")
P("Timing and consent. All laboratory values are treated as available at the time of prediction. It is not documented whether the tests were taken before or after the diagnosis, which would affect how realistic this assumption is. The dataset does not describe consent procedures beyond its public release.")
table([["Group", "Rows", "Patients", "Non-patients", "Share of patients"],
       ["Women", "142", "92", "50", "65%"],
       ["Men", "441", "324", "117", "73%"],
       ["All", "583", "416", "167", "71%"]])
P("Table 1. Class balance by sex in the original data (before duplicate removal).", italic=True, align=CENTER)

H1("3. Methods")
H2("3.1 Exploration and the skewed laboratory values")
P("Bilirubin (TB, DB), alkaline phosphatase and the two transaminases are strongly right-skewed (skewness 3 to 10.5): most values are near the normal range and a few are extremely high. Plain scaling lets these extreme values dominate a linear model. After a log(1+x) transformation, skewness falls to about 1.2–1.7, although the distributions are still right-skewed (Figure 1). The two classes overlap strongly in every single variable, so near-perfect separation is not expected.")
FIG("figures/fig1_skew.png", "Figure 1. Two skewed laboratory values before and after a log transformation.", 13)
H2("3.2 Preparation and split")
B("Domain rules only: the 13 duplicate rows are dropped; sex is encoded as Male = 1, Female = 0.")
B("Split first: a stratified 75/25 split on label and sex together (427 training rows, 143 test rows), with a fixed random seed. The test set contains 35 women (12 non-patients, 23 patients) and 108 men (29 non-patients, 79 patients).")
B("Statistics from the training data only: the median used for the 4 missing albumin/globulin values and the mean and standard deviation used for scaling are learned inside a scikit-learn pipeline that is fitted on the training set only and then applied unchanged to the test set.")
H2("3.3 Models")
B("Baseline (ZeroR): always predicts “patient”.")
B("Logistic regression with log-transformed skewed laboratory values and standardised features; class_weight = “balanced” so that the minority class is not ignored.")
B("Logistic regression without the log transformation, to measure the effect of the transformation (the optional extension).")
B("Random forest: 300 trees, at least 5 samples per leaf to limit overfitting on a small dataset, class_weight = “balanced”.")
H2("3.4 Evaluation")
P("Models are compared with 5-fold stratified cross-validation on the training set, then evaluated once on the held-out test set. Reported measures are sensitivity, specificity, balanced accuracy and ROC AUC, overall and separately for women and men. Because the female test group is small, 95% confidence intervals are obtained with a bootstrap: the test set is resampled 1000 times (separately within each sex and class) and the metrics are recomputed each time; the interval is the 2.5th to 97.5th percentile.")

H1("4. Results")
H2("4.1 Cross-validation on the training set")
table([["Model", "CV ROC AUC", "CV balanced accuracy"],
       ["ZeroR (majority)", "0.500 ± 0.000", "0.500 ± 0.000"],
       ["Logistic regression (raw labs)", "0.734 ± 0.045", "0.681 ± 0.047"],
       ["Logistic regression (log labs)", "0.741 ± 0.058", "0.677 ± 0.056"],
       ["Random forest", "0.706 ± 0.060", "0.638 ± 0.059"]])
P("Table 2. Mean ± standard deviation over the five folds.", italic=True, align=CENTER)
P("Both real models are clearly above the baseline. The differences between the models are smaller than one fold standard deviation: the log transformation (0.741 vs 0.734) and the choice between logistic regression and random forest (0.741 vs 0.706) cannot be separated from noise.")
H2("4.2 Held-out test set")
table([["Model", "Sensitivity", "Specificity", "Balanced acc.", "ROC AUC"],
       ["ZeroR (majority)", "1.00", "0.00", "0.50", "0.50"],
       ["Logistic regression (raw labs)", "0.57", "0.85", "0.71", "0.78"],
       ["Logistic regression (log labs)", "0.66", "0.81", "0.73", "0.80"],
       ["Random forest", "0.68", "0.68", "0.68", "0.73"]])
P("Table 3. Test-set results (143 rows).", italic=True, align=CENTER)
FIG("figures/fig2_models.png", "Figure 2. Test-set metrics by model.", 13)
P("ZeroR has 71% accuracy and sensitivity 1.00, but it finds no non-patient (specificity 0.00). This is why balanced accuracy and ROC AUC are used. Logistic regression with log labs is the best model on the test set (balanced accuracy 0.73, ROC AUC 0.80). In its standardised coefficients, albumin (negative), total protein, direct bilirubin and ALT (positive) have the largest weights; this is a description of the fitted model, not evidence of a causal effect.")
H2("4.3 Results by sex")
table([["Model", "Sex (n)", "Sensitivity", "Specificity", "Balanced acc.", "ROC AUC"],
       ["Logistic regression (log labs)", "Female (35)", "0.48", "0.75", "0.61", "0.70"],
       ["Logistic regression (log labs)", "Male (108)", "0.71", "0.83", "0.77", "0.83"],
       ["Random forest", "Female (35)", "0.52", "0.67", "0.59", "0.56"],
       ["Random forest", "Male (108)", "0.72", "0.69", "0.71", "0.78"]])
P("Table 4. Test-set results by sex.", italic=True, align=CENTER)
P("For both models sensitivity is lower in women: logistic regression finds 48% of women with liver disease against 71% of men. The bootstrap intervals show how uncertain this is (Figure 3). For logistic regression the female sensitivity interval is 0.30 to 0.70 and the male-minus-female sensitivity gap is 0.23 (95% interval 0.01 to 0.45), while the ROC AUC gap of 0.13 has an interval from −0.06 to 0.35, which includes zero. For the random forest the pattern is the opposite: the sensitivity gap is 0.19 (−0.03 to 0.42) and the ROC AUC gap is 0.22 (0.01 to 0.43). Both models point in the same direction, but with 35 women in the test set neither shows a reliable difference.")
FIG("figures/fig3_by_sex_ci.png", "Figure 3. Test-set sensitivity and ROC AUC by sex with 95% bootstrap intervals.", 13)
P("The reasons for the gap were not tested. Possible explanations are the smaller number of women in training (about a quarter of the data), a different base rate (65% of women against 73% of men are patients) and different laboratory ranges by sex.")

H1("5. Limitations")
B("Small data and small subgroups. With 143 test rows, and 35 women, every estimate is uncertain; a different random split could change the ranking of the models.")
B("One region and unknown period. The data comes from one region of India with no collection years; results may not transfer to other populations, laboratories or time periods.")
B("Label quality and circularity. The label criteria are not documented, and bilirubin and enzymes are part of how liver disease is diagnosed, which can make the task look easier than real early screening.")
B("No external validation. Only one internal split and cross-validation were used. No calibration, no threshold tuning for a clinical target sensitivity and no check on data from another site were done.")
B("Possible harm. A false “non-patient” result could delay care, and the lower sensitivity in women could mean that more women are missed. Before any real use the model would need external validation, calibration, clinical review of the label and a prospective study. This project is for teaching only.")
H2("Recommendations for collecting better data")
B("Collect more women and record how the participants were selected, so that per-sex results rest on a few hundred women.")
B("Document the label: who assigned it, by which criteria, and whether the tests were taken before or after diagnosis.")
B("Add anonymised patient identifiers, collection year and site, to allow time- and site-based validation and to detect repeated patients (13 duplicate rows were found here).")
B("Record why a test is missing, because a missing test can itself carry information.")
B("Add clinical context such as alcohol use, viral hepatitis status, medications and imaging, and include controls from the same clinics.")

H1("6. Conclusion")
P("Blood-test values carry some information about liver disease in this dataset: both models beat the majority-class baseline, and logistic regression with log-transformed laboratory values is the best on the test set (balanced accuracy 0.73, ROC AUC 0.80). The log transformation reduces skewness but does not clearly improve performance, and the simple, interpretable logistic regression is not clearly worse than the random forest. Women are found less often than men by both models (sensitivity 0.48 against 0.71 for logistic regression), but with 35 women in the test set the evidence is suggestive rather than conclusive. A larger and better documented dataset, collected with more women, is needed before any claim about unequal performance can be made. The models are a classroom exercise and not a tool for real clinical use.")

H1("7. Contributions")
table([["Member", "GitHub", "Responsibilities", "Parts"],
       ["Burak Mert Kılınç (210205026)", "@bmertkilinc", "Individual project: all parts, with the AI assistance described in Section 8", "Notebook, README, report, video"]])
P("This is an individual project, so all work is attributed to one member. The commit history of the repository is from the account @bmertkilinc only.")

H1("8. External code, libraries and AI tools")
table([["What", "Used for", "Where"],
       ["pandas, NumPy, scikit-learn, Matplotlib, Jupyter/nbconvert, python-docx", "Data handling, models, metrics, plots, running the notebook, building this report", "Notebook, report scripts"],
       ["UCI ILPD dataset (CC BY 4.0)", "The data", "data/ilpd.csv"],
       ["Claude (Anthropic AI assistant)", "Drafting and running the notebook code, the README and this report; checking the results against the notebook output", "Notebook, README, report"]])
P("Only the public ILPD dataset was given to the AI tool. No identifiable health data was uploaded to any online tool.")

H1("References")
P("Ramana, B. V. & Venkateswarlu, N. B. (2022). ILPD (Indian Liver Patient Dataset). UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset")
P("Pedregosa, F. et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.")
P("Presentation video: [link to be added at submission].")
d.save("final_report.docx")
print("saved")
