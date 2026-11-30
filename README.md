# Global GitHub Developer Activity Analytics

A simple, clear analytics dashboard that looks at what people built on GitHub during one full day.

---

## What is This Project About?

### 1. What is GitHub?
Imagine a giant worldwide playground where people from every country come together to build things with computers. Instead of building with blocks or sand, they build apps, games, and tools using code. This playground is called GitHub.

### 2. What is an Event?
Whenever someone plays on GitHub, they do an action. For example:
- Saving new code is an action.
- Asking a friend to check their work is an action.
- Writing a helpful comment is an action.
- Making a new project folder is an action.

In computer science, we call every single action an **event**.

### 3. Why Did We Need Big Data Tools?
In just one single day (25 November 2026), people on GitHub did **120,534 actions**. 

If you tried to count that many actions in a normal notebook, your hand would get tired! That is why we used special helper tools called:
- **Hadoop (HDFS):** A giant digital warehouse with many rooms to hold all the raw files safely.
- **Apache Spark:** A super-fast engine that sorts and cleans the messy files.
- **Apache Hive:** A smart library system that groups and counts the numbers using simple questions called queries.
- **Streamlit and Plotly:** A drawing program that turns the counted numbers into colorful charts and neat buttons that anyone can click on.

---

## Pictures of the Dashboard

Our dashboard is split into separate pages so you can look at one idea at a time without feeling overwhelmed. Here is what each page looks like:

### Page 1: Executive Overview
This is the front cover of our report. It shows the big numbers all at once:
- Total Events: 120,534 actions
- Different kinds of actions: 16 categories
- The busiest hour: 9:00 PM UTC (21:00)
- How many hours we tracked: All 24 hours of the day

![Executive Overview](assets/screenshots/01_executive_overview.png)

---

### Page 2: Event Distribution Comparison
This page shows what kinds of actions happened most often.
- The number one action was **PullRequestEvent** (34,772 times). This means asking a teammate to look at your work before putting it into the main project.
- The number two action was **PushEvent** (23,889 times). This means sending your finished work to the playground.

![Event Distribution](assets/screenshots/02_event_distribution.png)

---

### Page 3: Temporal Activity (Busy Hours)
This page shows what time of day people were awake and working.
- It shows a line that goes up and down over all 24 hours.
- Early in the morning (1:00 AM UTC), things were quiet with only 2,898 actions.
- Late in the evening (9:00 PM UTC), things got super busy with 16,749 actions because people in many time zones were working at the same time.

![Temporal Activity](assets/screenshots/03_temporal_activity.png)

---

### Page 4: Repository Comparison
On GitHub, every project has its own folder called a **repository**.
- This page shows the 15 busiest project folders.
- The busiest one was called `open-goat/pequalnp-proofs` with 342 actions, closely followed by `code-with-abhi-i5/CodePulse` with 340 actions.
- You can even type into the search box to find any project name quickly.

![Repository Comparison](assets/screenshots/04_repository_comparison.png)

---

### Page 5: GitHub Actor Comparison (Helper Robots)
This page shows who did the most actions.
- Interestingly, the busiest workers on GitHub are not humans! They are computer programs called **robots** or **bots**.
- The biggest helper is `github-actions[bot]`, which ran tests and checked code 13,313 times all by itself.
- Another robot is `dependabot[bot]`, which helps keep projects safe from bugs.

![Actor Comparison](assets/screenshots/05_actor_comparison.png)

---

### Page 6: Event Action Comparison
This page looks deeper inside each action.
- When someone opens a pull request, did they just open it, or did they accept it (merge it)?
- This page shows that 14,416 pull requests were opened, and 12,462 were merged and accepted into projects.

![Event Action Comparison](assets/screenshots/06_action_comparison.png)

---

### Page 7: The Big Data Pipeline
This page shows the journey the data took. Like a toy train on tracks, the data moved in 7 simple steps:
1. **GH Archive:** We gathered the raw records from the internet.
2. **Hadoop HDFS:** We stored them across distributed storage disks.
3. **Apache Spark:** We cleaned them up and turned them into neat columns.
4. **Parquet Storage:** We packed them tightly so they take up less space.
5. **Apache Hive:** We counted them and organized them with SQL tables.
6. **TSV Exports:** We saved the counted tables as text files.
7. **Streamlit Dashboard:** We drew the graphs on the screen for you to see.

![Pipeline and Data Quality](assets/screenshots/07_pipeline_quality.png)

---

### Page 8: The Data Export Center
This page lets you take the data home with you!
- You can save all the tables together as a ZIP file.
- Or you can pick any single table and download it as a CSV, TSV, or JSON file.
- You can also see a live preview of the table right on your screen before you download it.

![Data Export Center](assets/screenshots/08_export_center.png)

---

## How to Run This Dashboard on Your Computer

Running the dashboard takes just three simple steps:

### Step 1: Open Your Terminal
Open PowerShell or your command prompt in the project folder:
```bash
cd "C:\Users\St Joseph KG\Desktop\Projects\GitHub_BDA"
```

### Step 2: Install the Helper Packages
Make sure you have Python installed, then install the needed packages:
```bash
pip install -r requirements.txt
```

### Step 3: Start the Dashboard
Type this single command and press Enter:
```bash
streamlit run app.py
```

Your web browser will pop open automatically, and you can click on any page you want to explore!

---

## Project Structure

```text
GitHub_BDA/
|-- app.py                     # Main dashboard controller and page navigation
|-- data_loader.py             # Loads and checks the data files
|-- charts.py                  # Draws the clean charts
|-- styles.py                  # Sets up colors and typography
|-- test_dashboard.py          # Checks that all the math is 100% correct
|-- test_multipage.py          # Checks that page switching and downloads work
|-- requirements.txt           # List of Python tools needed
|-- assets/
|   `-- screenshots/           # Images of the dashboard pages
|-- views/
|   |-- overview.py            # Overview page
|   |-- event_distribution.py  # Event types comparison page
|   |-- temporal_activity.py   # Busy hours comparison page
|   |-- repository_analytics.py# Top projects comparison page
|   |-- actor_analytics.py     # Top helpers and bots comparison page
|   |-- action_analytics.py    # Sub-actions comparison page
|   |-- pipeline_quality.py    # Data journey and checks page
|   `-- export_center.py       # Data download center page
`-- shared_data/               # The real Hive data tables (untouched)
    |-- event_distribution.tsv
    |-- hourly_activity.tsv
    |-- top_repositories.tsv
    |-- top_actors.tsv
    `-- top_actions.tsv
```

---

## True Data Guarantee

Every chart, number, and table in this dashboard comes directly from our real Apache Hive analytics run. No made-up numbers, no fake users, and no pretend events were used.
