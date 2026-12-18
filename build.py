import csv, numpy as np
from scipy import stats
H=lambda s:s
# ---------- sample data (same as the Excel workshop) ----------
D={}
D['p2_income']=("household_income.csv",["S_No","Household_Head","Monthly_Income"],
 [(1,"Murugan",8500),(2,"Selvi",12000),(3,"Kannan",9500),(4,"Pandian",15000),(5,"Valarmathi",11000),(6,"Ganesan",9500),(7,"Natarajan",45000),(8,"Kaveri",10500),(9,"Palani",13000),(10,"Rukmani",9500)])
D['p3_edu']=("shg_education.csv",["S_No","Respondent","Education_Level"],
 [(1,"Meenakshi","Primary"),(2,"Lakshmi","Illiterate"),(3,"Selvi","Secondary"),(4,"Kavitha","Higher Secondary"),(5,"Parvathi","Primary"),(6,"Sumathi","Graduate"),(7,"Radha","Primary"),(8,"Revathi","Secondary"),(9,"Valli","Illiterate"),(10,"Annapoorani","Higher Secondary")])
D['p4_asha']=("asha_job_satisfaction.csv",["S_No","ASHA_Worker","Q1_Overworked","Q2_Proud","Q3_Valued","Q4_Choose_Again"],
 [(1,"Sarala",2,4,4,5),(2,"Mythili",2,4,4,4),(3,"Fathima",3,3,3,3),(4,"Jayanthi",1,5,5,5),(5,"Rukmini",4,2,2,2),(6,"Shanthi",2,3,4,4),(7,"Vasanthi",4,2,3,3),(8,"Thenmozhi",1,4,5,4),(9,"Amudha",4,3,2,2),(10,"Poongodi",2,5,4,5)])
D['p5_school']=("schooling_income.csv",["S_No","Household_Head","Schooling_Years","Income_000"],
 [(1,"Arumugam",5,11),(2,"Bhuvana",8,9),(3,"Chandran",10,14),(4,"Devaki",10,12),(5,"Elango",12,18),(6,"Fathima",12,15),(7,"Gopal",14,17),(8,"Hema",15,24),(9,"Ilango",16,20),(10,"Janaki",18,28)])
A=[52,61,48,70,55,63,58,66];B=[68,74,59,81,72,65,77,70]
D['p6_ttest']=("financial_literacy_training.csv",["S_No","Training","Score"],
 [(i+1,"Without",a) for i,a in enumerate(A)]+[(9+i,"With",b) for i,b in enumerate(B)])
rows=[]
for res,counts in (("Rural",(30,12,8)),("Urban",(10,15,25))):
    for lvl,c in zip(("Low","Medium","High"),counts): rows+= [(res,lvl)]*c
D['p7_chi']=("digital_payment_use.csv",["Household_ID","Residence","UPI_Use"],[(i+1,r,l) for i,(r,l) in enumerate(rows)])
W={"Thanjavur":[650,700,620,680,720,660],"Madurai":[560,600,580,540,610,570],"Ramanathapuram":[500,540,520,480,560,510]}
D['p8_anova']=("labourer_wages.csv",["S_No","District","Weekly_Wage"],
 [(n,d,w) for n,(d,w) in enumerate(((d,w) for d,v in W.items() for w in v),1)])
D['p9_mreg']=("schooling_experience_income.csv",["S_No","Household_Head","Schooling_Years","Experience_Years","Income_000"],
 [(1,"Arumugam",5,20,13),(2,"Bhuvana",8,6,11),(3,"Chandran",10,15,16),(4,"Devaki",10,8,14),(5,"Elango",12,18,23),(6,"Fathima",12,5,15),(7,"Gopal",14,10,19),(8,"Hema",15,12,25),(9,"Ilango",16,4,20),(10,"Janaki",18,9,28)])
for f,h,r in D.values():
    with open("data/"+f,"w",newline="",encoding="utf-8") as o: w=csv.writer(o); w.writerow(h); w.writerows(r)

# ---------- HTML helpers (same markup as the Tally pages) ----------
def tbl(h,rows): return "<table><thead><tr>"+"".join(f"<th>{x}</th>" for x in h)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table>"
def see(t): return f'<div class="see"><strong>You should see:</strong> {t}</div>'
def step(p,n,title,body,op=True):
    return (f'<section class="step" id="p{p}-s{n}"><details{" open" if op else ""}><summary data-title="{title}"><span class="num"><span>{n}</span></span><span>{title}</span></summary>'
            f'<div class="stepbody">{body}<label class="done-row"><input type="checkbox" data-key="p{p}-s{n}" data-collapse> Mark this step as done</label></div></details></section>')
def page(n,title,lead,chips,objs,intro,steps,note=""):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="color-scheme" content="light dark">
<title>Program {n}: {title} | Jamovi Lab</title><meta name="description" content="{lead}"><link rel="stylesheet" href="style.css"><script src="programs.js"></script><script src="script.js" defer></script></head>
<body data-program="{n}"><main><h1>Program {n}: {title}</h1><p class="lead">{lead}</p>
<div class="meta">{"".join(f'<span class="chip">{c}</span>' for c in chips)}</div>
<noscript><p class="warning">Menu and progress ticks need JavaScript. <a href="index.html">Back to all programs</a>.</p></noscript>
<div class="objectives"><strong>After this program you will be able to:</strong><ol>{"".join(f"<li>{o}</li>" for o in objs)}</ol></div>
{intro}<h2>Steps</h2>{"".join(steps)}{note}</main>
<footer>Jamovi for Social Science Research &middot; sample data are illustrative</footer></body></html>'''
dl=lambda f:f'<p>Download the data file: <a href="data/{f}" download><code>{f}</code></a> (or type the data yourself in Step 2).</p>'

# ---------- Program 1: Getting started and data entry ----------
d=D['p2_income']
inc=np.array([r[2] for r in d[2]])
s1=[
step(1,1,"Install jamovi","<ol><li>Open <strong>jamovi.org/download</strong> and choose your system (Windows, macOS, Linux or ChromeOS). jamovi is free.</li><li>Install it and open it. No internet is needed after installation.</li><li>No installation possible? Use jamovi cloud from the same website.</li></ol>"+see("a window with an empty spreadsheet on the left and an empty <em>Results</em> panel on the right.")),
step(1,2,"Enter data by typing",f"<p>Click the first empty cell and type the 10 households below, one row per household, moving with <code>Enter</code> or the arrow keys.</p>"+tbl(["S_No","Household_Head","Monthly_Income"],[(r[0],r[1],r[2]) for r in d[2]])+"<p><strong>Tip:</strong> use underscores, not spaces, in variable names.</p>"+see("10 rows and 3 columns. jamovi has already guessed the type of each column.")),
step(1,3,"Set the variable type","<p>Double-click a column header to open the variable setup panel.</p>"+tbl(["Column","Measure type","Data type"],[("S_No","ID","Integer"),("Household_Head","ID","Text"),("Monthly_Income","Continuous","Integer")])+"<p><strong>Continuous</strong> = numbers you can average; <strong>Ordinal</strong> = ordered categories (Primary &lt; Secondary); <strong>Nominal</strong> = unordered categories (gender); <strong>ID</strong> = labels, not analysed.</p>"+see("a small icon beside each header showing its measure type.")),
step(1,4,"Import a CSV file instead",f"<ol><li>Click the menu <strong>&#9776;</strong> (top left) &rarr; <strong>Open</strong> &rarr; <strong>Browse</strong>.</li><li>Choose <code>{d[0]}</code> from the <code>data</code> folder.</li><li>Check that every column has the right measure type.</li></ol>"+dl(d[0])),
step(1,5,"Save your work","<p>Menu &#9776; &rarr; <strong>Save as</strong> and save as a <code>.omv</code> file. The data, settings <em>and</em> analyses are stored together.</p>"+see("the file name appears at the top of the window.")),
step(1,6,"Compute a new variable (preview)","<p>Select the <strong>Data</strong> tab &rarr; <strong>Compute</strong>. Name it <code>Income_000</code>, type <code>Monthly_Income / 1000</code> in the formula box and press <code>Enter</code>. To reverse-code a 5-point item you would write <code>6 - Q1</code>; you will do this in Program 10."),
]
pg1=page(1,"Getting Started and Data Entry","Install jamovi, understand the screen, enter data, set variable types, import CSV and save.",["jamovi","Data entry","About 30 min"],
 ["Install and open jamovi.","Enter data by typing and by importing a CSV file.","Choose the correct measure type for each variable.","Save an .omv file and compute a new variable."],
 '<h2>Concepts in brief</h2><ul><li>jamovi has two panels: the <strong>spreadsheet</strong> (left) and the <strong>results</strong> (right). Results update automatically when you change options or data.</li><li>One row = one case (a person, a household). One column = one variable.</li><li>The measure type decides which analyses jamovi offers sensibly.</li></ul><div class="warning"><strong>Menus differ slightly between jamovi versions.</strong> If a button is not where shown, look for it under the ribbon tabs <em>Variables, Data, Analyses, Edit</em>.</div>',s1)

# ---------- Program 2: Descriptive statistics ----------
m,md,sd=inc.mean(),np.median(inc),inc.std(ddof=1); sk=stats.skew(inc,bias=False); cv=sd/m*100
s2=[
step(4,1,"Open the data",f"<p>Open <code>{d[0]}</code> (Program 1, Step 4) or enter the data again.</p>"+dl(d[0])),
step(4,2,"Open Descriptives","<p>Click the <strong>Analyses</strong> tab &rarr; <strong>Exploration</strong> &rarr; <strong>Descriptives</strong>. Move <code>Monthly_Income</code> into <strong>Variables</strong> with the arrow button."),
step(4,3,"Choose the statistics","<p>Open <strong>Statistics</strong> and tick:</p><ul><li><strong>Sample size</strong>: N and Missing</li><li><strong>Central tendency</strong>: Mean, Median, Mode</li><li><strong>Dispersion</strong>: Std. deviation, Minimum, Maximum, Range</li><li><strong>Distribution</strong>: Skewness</li></ul>"+see("a table titled <em>Descriptives</em> with the values below.")),
step(4,4,"Compare with the results",tbl(["Measure","jamovi result","Meaning"],[("Mean",f"{m:,.0f}","Average monthly income (Rs.)"),("Median",f"{md:,.0f}","Half the households earn less"),("Mode","9500","Most frequent income (3 of 10)"),("Std. deviation",f"{sd:,.0f}","Typical distance from the mean"),("Minimum / Maximum","8500 / 45000",f"Range = {inc.max()-inc.min():,.0f}"),("Skewness",f"{sk:.2f}","Positive: long tail of high incomes")])+f"<p>jamovi has no CV box. Calculate it by hand: CV = SD / Mean &times; 100 = <strong>{cv:.1f}%</strong>.</p>"+see("mean (Rs. 14,350) well above median (Rs. 10,750). The high income of Natarajan pulls the mean up, so report the <strong>median</strong> as the typical income.")),
step(4,5,"Draw the plots","<p>Open <strong>Plots</strong> and tick <strong>Histogram</strong> and <strong>Box plot</strong>. Tick <strong>Label outliers</strong> in the box plot options.</p>"+see("a right-skewed histogram and a box plot with one flagged outlier: row 7 (Natarajan).")),
step(4,6,"What-if experiment","<p>Change Natarajan's income from 45000 to 14000 in the spreadsheet. Watch the mean, SD and skewness update at once; the median hardly moves. Undo the change afterwards (<code>Ctrl + Z</code>).</p>"),
step(4,7,"Write the result",f'<div class="see"><strong>Report:</strong> Monthly household income was right-skewed (Mdn = Rs. {md:,.0f}, M = Rs. {m:,.0f}, SD = Rs. {sd:,.0f}, skewness = {sk:.2f}, N = 10).</div>'),
]
pg2=page(4,"Descriptive Statistics","Central tendency, dispersion and shape of household income, using jamovi's Descriptives.",["jamovi","Descriptives","About 30 min"],
 ["Run Descriptives and choose statistics.","Read mean, median, mode, SD and skewness.","Explain why the median suits skewed income data.","Report descriptive results in APA style."],
 '<h2>Case study</h2><p>What is the typical monthly income of households in a Tamil Nadu village, and how unequal is it? (Same data as Program 1 of the Excel workshop, so you can cross-check.)</p><h2>Concepts in brief</h2><ul><li><strong>Mean</strong> uses every value and is pulled by extremes; <strong>median</strong> is the middle value.</li><li><strong>SD</strong> is the typical distance from the mean; <strong>CV</strong> = SD/Mean &times; 100 is unit-free.</li><li><strong>Skewness &gt; 0</strong> means a long right tail.</li></ul>',s2,
 '<div class="warning"><strong>Excel cross-check:</strong> jamovi and Excel agree because both use the sample SD and the adjusted skewness (G1).</div>')

# ---------- Program 2: Data cleaning and preparation ----------
d4=D['p4_asha']
s2c=[
step(2,1,"Open the raw data",f"<p>Open <code>{d4[0]}</code>: responses of 10 ASHA workers to four Likert items (1 = Strongly disagree ... 5 = Strongly agree). Q1 is negatively worded.</p>"+dl(d4[0])),
step(2,2,"Label the values","<p>Double-click <code>Q2_Proud</code>. In the setup panel click the level list and add labels 1 = Strongly disagree ... 5 = Strongly agree. Repeat for Q3 and Q4. Set the measure type of all four items to <strong>Ordinal</strong>."),
step(2,3,"Reverse-code the negative item","<p>Select <code>Q1_Overworked</code> &rarr; <strong>Data</strong> tab &rarr; <strong>Transform</strong>. Name the new variable <code>Q1_R</code>, choose <em>Create new transform</em>, and in the rule box type <code>6 - $source</code>. Check: a 1 becomes 5, a 4 becomes 2."+see("worker 1 (Q1 = 2) gets Q1_R = 4; worker 5 (Q1 = 4) gets 2.")),
step(2,4,"Compute the satisfaction score","<p><strong>Data</strong> &rarr; <strong>Compute</strong>. Name <code>Satisfaction</code>, formula <code>MEAN(Q1_R, Q2_Proud, Q3_Valued, Q4_Choose_Again)</code>. Set the type to Continuous."+see("Sarala = 4.25, Fathima = 3.00, Jayanthi = 5.00, Rukmini = 2.00.")),
step(2,5,"Filter cases","<p>Open the <strong>Data</strong> tab &rarr; <strong>Filters</strong> and type <code>Satisfaction &gt;= 4</code>. Excluded rows turn grey and are left out of every analysis. Switch the filter off with its eye icon to bring them back. Never delete rows to filter."),
step(2,6,"Check for problems","<p>Run <strong>Exploration &rarr; Descriptives</strong> on all variables and look at <em>Missing</em>, <em>Minimum</em> and <em>Maximum</em>. A 5-point item with a maximum of 55 is a typing error. Fix it in the spreadsheet, not in your notes."),
]
pg2c=page(2,"Data Cleaning and Preparation","Value labels, reverse-coding, computing scores, filters and basic error checks before any analysis.",["jamovi","Data preparation","About 40 min"],
 ["Label variables and values.","Reverse-code negatively worded items.","Compute a composite score.","Filter cases without deleting them.","Screen data for entry errors."],
 '<h2>Concepts in brief</h2><ul><li>Clean data first: every later result is only as good as the spreadsheet.</li><li>Keep the raw data unchanged; make new variables for recodes and scores.</li><li>On a 5-point scale, <strong>reversed score = 6 - original</strong> (for a 7-point scale use 8 - original).</li></ul>',s2c)
open("program-2.html","w",encoding="utf-8").write(pg2c)

open("program-1.html","w",encoding="utf-8").write(pg1); open("program-4.html","w",encoding="utf-8").write(pg2)
print(m,md,sd,sk,cv)
