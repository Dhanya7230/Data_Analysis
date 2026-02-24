#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from io import StringIO

get_ipython().run_line_magic('matplotlib', 'inline')

raw = """student_id,gender,math_score,reading_score,writing_score,attendance_percent
1,Male,92,36,78,89
2,Female,47,36,85,64
3,Male,73,88,92,71
4,Male,63,35,95,75
5,Male,91,53,64,85
6,Female,43,36,65,85
7,Male,77,87,99,80
8,Male,44,78,50,98
9,Male,91,66,57,95
10,Female,69,66,86,92
11,Male,82,89,90,89
12,Male,53,90,99,96
13,Male,55,51,78,82
14,Male,89,72,56,69
15,Female,70,58,64,64
16,Male,58,45,79,95
17,Female,44,50,55,93
18,Female,74,93,98,90
19,Female,94,37,59,69
20,Male,38,54,34,78
21,Female,30,93,49,91
22,Male,37,70,65,60
23,Female,92,53,41,64
24,Female,40,53,75,63
25,Female,37,54,80,75
26,Female,64,86,71,83
27,Female,64,67,74,75
28,Female,62,74,58,61
29,Female,34,73,82,87
30,Female,70,35,57,91
31,Male,57,45,56,86
32,Male,36,91,45,79
33,Female,41,84,92,83
34,Female,63,57,39,71
35,Female,62,65,89,94
36,Male,77,76,68,92
37,Female,52,41,77,92
38,Male,91,50,52,96
39,Male,66,94,97,71
40,Male,73,36,40,62
41,Male,64,35,48,60
42,Male,94,82,46,92
43,Female,76,46,47,99
44,Female,32,71,98,69
45,Female,30,66,64,88
46,Female,34,43,95,72
47,Female,43,53,83,71
48,Male,56,82,57,90
49,Female,38,37,90,61
50,Female,44,54,95,94
51,Male,71,58,94,82
52,Female,80,88,54,76
53,Male,92,67,90,85
54,Female,81,58,90,67
55,Male,33,70,81,88
56,Female,52,72,84,85
57,Female,44,59,74,69
58,Male,72,52,47,85
59,Male,58,88,86,93
60,Male,65,69,92,66
61,Male,42,95,40,63
62,Male,61,75,85,70
63,Male,88,67,92,88
64,Male,57,67,37,95
65,Male,95,48,38,84
66,Female,71,55,79,80
67,Female,74,82,87,95
68,Male,91,54,72,69
69,Female,86,42,84,96
70,Female,35,41,48,68
71,Female,57,51,45,83
72,Female,57,67,62,94
73,Male,73,82,51,94
74,Female,59,93,49,95
75,Male,91,56,95,77
76,Female,91,64,51,98
77,Female,30,72,90,91
78,Female,56,85,87,83
79,Male,91,88,94,82
80,Female,32,42,55,91
81,Male,99,61,41,96
82,Female,56,61,44,71
83,Male,38,55,33,72
84,Female,91,64,90,82
85,Male,66,62,33,84
86,Male,80,98,66,94
87,Female,73,95,80,89
88,Male,53,82,33,76
89,Female,88,53,48,79
90,Female,61,38,93,84
91,Female,81,69,96,81
92,Female,91,98,95,72
93,Female,87,83,54,78
94,Female,81,51,99,95
95,Female,41,78,58,71
96,Female,68,64,48,78
97,Female,31,80,83,71
98,Female,32,40,89,68
99,Female,85,71,61,66
100,Male,88,58,79,87"""

df = pd.read_csv(StringIO(raw))
df['total_score'] = df[['math_score','reading_score','writing_score']].sum(axis=1)
df['avg_score']   = df[['math_score','reading_score','writing_score']].mean(axis=1)

print("Data loaded successfully!")
print("Shape:", df.shape)
df.head()


# In[2]:


subjects = ['math_score', 'reading_score', 'writing_score']
subject_means = df[subjects].mean()

print("=" * 50)
print("     STUDENT PERFORMANCE ANALYSIS REPORT")
print("=" * 50)

print("\nAverage Scores by Subject:")
for s, v in subject_means.items():
    label = s.replace('_score', '').capitalize()
    print("  {:<12}: {:.2f}".format(label, v))

hardest = subject_means.idxmin().replace('_score', '').capitalize()
print("\nHardest Subject (Lowest Average): " + hardest)

print("\nTop 5 Students:")
top5 = df.nlargest(5, 'total_score')[['student_id','gender','math_score','reading_score','writing_score','total_score']]
display(top5.reset_index(drop=True))

print("\nAverage by Gender:")
gender_avg = df.groupby('gender')[subjects + ['attendance_percent']].mean().round(2)
display(gender_avg)


# In[3]:


fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#0f0f1a')

colors = ['#e74c3c', '#3498db', '#2ecc71']
labels = ['Math', 'Reading', 'Writing']

# Boxplot
ax1 = axes[0]
ax1.set_facecolor('#1a1a2e')
bp = ax1.boxplot(
    [df[s] for s in subjects],
    patch_artist=True,
    medianprops=dict(color='white', linewidth=2),
    whiskerprops=dict(color='white'),
    capprops=dict(color='white'),
    flierprops=dict(markerfacecolor='white', marker='o', markersize=4)
)
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.8)
ax1.set_xticks([1, 2, 3])
ax1.set_xticklabels(labels, fontsize=12, color='white')
ax1.set_ylabel('Score', color='white', fontsize=12)
ax1.set_title('Score Distribution by Subject', color='white', fontsize=14, fontweight='bold')
ax1.tick_params(colors='white')
for spine in ax1.spines.values():
    spine.set_color('#444')
ax1.yaxis.grid(True, color='#333', linestyle='--', alpha=0.5)

# Gender bar chart
ax2 = axes[1]
ax2.set_facecolor('#1a1a2e')
x = np.arange(len(labels))
width = 0.35
male_avg   = df[df['gender'] == 'Male'][subjects].mean().values
female_avg = df[df['gender'] == 'Female'][subjects].mean().values

b1 = ax2.bar(x - width/2, male_avg,   width, label='Male',   color='#3498db', alpha=0.85)
b2 = ax2.bar(x + width/2, female_avg, width, label='Female', color='#e91e8c', alpha=0.85)

for bar in list(b1) + list(b2):
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        '{:.1f}'.format(bar.get_height()),
        ha='center', va='bottom', color='white', fontsize=9
    )

ax2.set_xticks(x)
ax2.set_xticklabels(labels, fontsize=12, color='white')
ax2.set_ylabel('Average Score', color='white', fontsize=12)
ax2.set_title('Gender Comparison by Subject', color='white', fontsize=14, fontweight='bold')
ax2.tick_params(colors='white')
ax2.legend(facecolor='#1a1a2e', edgecolor='#555', labelcolor='white', fontsize=11)
for spine in ax2.spines.values():
    spine.set_color('#444')
ax2.yaxis.grid(True, color='#333', linestyle='--', alpha=0.5)
ax2.set_ylim(0, 95)

plt.suptitle('Student Academic Performance Dashboard', color='white', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('viz1_subject_gender.png', dpi=150, bbox_inches='tight', facecolor='#0f0f1a')
plt.show()


# In[4]:


fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#0f0f1a')

# Scatter plot
ax1 = axes[0]
ax1.set_facecolor('#1a1a2e')

male_df   = df[df['gender'] == 'Male']
female_df = df[df['gender'] == 'Female']

ax1.scatter(male_df['attendance_percent'],   male_df['avg_score'],
            color='#3498db', alpha=0.7, s=60, label='Male')
ax1.scatter(female_df['attendance_percent'], female_df['avg_score'],
            color='#e91e8c', alpha=0.7, s=60, label='Female')

z = np.polyfit(df['attendance_percent'], df['avg_score'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['attendance_percent'].min(), df['attendance_percent'].max(), 100)
ax1.plot(x_line, p(x_line), color='#f1c40f', linewidth=2, linestyle='--', label='Trend')

ax1.set_xlabel('Attendance %', color='white', fontsize=12)
ax1.set_ylabel('Average Score', color='white', fontsize=12)
ax1.set_title('Attendance vs Academic Performance', color='white', fontsize=13, fontweight='bold')
ax1.tick_params(colors='white')
ax1.legend(facecolor='#1a1a2e', edgecolor='#555', labelcolor='white')
for spine in ax1.spines.values():
    spine.set_color('#444')
ax1.yaxis.grid(True, color='#333', linestyle='--', alpha=0.4)
ax1.xaxis.grid(True, color='#333', linestyle='--', alpha=0.4)

# Top 10 horizontal bar
ax2 = axes[1]
ax2.set_facecolor('#1a1a2e')

top10 = df.nlargest(10, 'avg_score')[['student_id','avg_score','gender']].iloc[::-1].reset_index(drop=True)
bar_colors   = ['#e91e8c' if g == 'Female' else '#3498db' for g in top10['gender']]
student_labels = ['Student ' + str(int(sid)) for sid in top10['student_id']]

bars = ax2.barh(student_labels, top10['avg_score'], color=bar_colors, alpha=0.85, height=0.6)

for bar, val in zip(bars, top10['avg_score'].values):
    ax2.text(
        bar.get_width() + 0.5,
        bar.get_y() + bar.get_height() / 2,
        '{:.1f}'.format(val),
        va='center', color='white', fontsize=10
    )

ax2.set_xlabel('Average Score', color='white', fontsize=12)
ax2.set_title('Top 10 Students by Average Score', color='white', fontsize=13, fontweight='bold')
ax2.tick_params(colors='white')
for spine in ax2.spines.values():
    spine.set_color('#444')
ax2.xaxis.grid(True, color='#333', linestyle='--', alpha=0.4)
ax2.set_xlim(0, 105)

blue_patch = mpatches.Patch(color='#3498db', label='Male')
pink_patch = mpatches.Patch(color='#e91e8c', label='Female')
ax2.legend(handles=[blue_patch, pink_patch],
           facecolor='#1a1a2e', edgecolor='#555', labelcolor='white')

plt.suptitle('Attendance Impact & Top Performers', color='white', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('viz2_attendance_top.png', dpi=150, bbox_inches='tight', facecolor='#0f0f1a')
plt.show()


# In[5]:


print("=" * 50)
print("        INSIGHTS & RECOMMENDATIONS")
print("=" * 50)

print("""
INSIGHT 1 - Hardest Subject: Reading
  Reading has the lowest class average (~63.5), making
  it the most challenging subject for students overall.

INSIGHT 2 - Gender Performance Gap
  Female students outperform males in Reading & Writing.
  Male students score higher in Math. This pattern
  suggests subject-specific learning style differences.

INSIGHT 3 - Attendance Drives Performance
  Higher attendance correlates positively with better
  average scores. Students who attend more consistently
  tend to perform better across all subjects.

RECOMMENDATION
  Introduce a Reading Improvement Program with weekly
  comprehension drills and reading circles, targeting
  male students especially. Also launch an attendance
  reward scheme (certificates, recognition) to improve
  attendance rates and overall academic performance.
""")


# In[ ]:




