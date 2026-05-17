import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

sns.set_style('darkgrid')
plt.rcParams['figure.dpi'] = 150
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10

DATASET_PATH = 'globalterrorismdb_0718dist.csv'
OUTPUT_DIR = 'outputs'

COLS = [
    'iyear', 'imonth', 'iday', 'country_txt', 'region_txt',
    'city', 'latitude', 'longitude', 'attacktype1_txt',
    'targtype1_txt', 'weaptype1_txt', 'gname',
    'nkill', 'nwound', 'success', 'suicide',
    'property', 'INT_LOG', 'INT_IDEO', 'INT_MISC', 'INT_ANY'
]

print('Loading dataset...')
df = pd.read_csv(DATASET_PATH, encoding='latin-1', usecols=COLS, low_memory=False)
print(f'Loaded: {df.shape[0]:,} rows x {df.shape[1]} columns')

df['nkill'] = df['nkill'].fillna(0)
df['nwound'] = df['nwound'].fillna(0)
df['total_casualties'] = df['nkill'] + df['nwound']
df['imonth'] = df['imonth'].replace(0, np.nan)
df['iday'] = df['iday'].replace(0, np.nan)
df['decade'] = (df['iyear'] // 10) * 10

print(f'Year range: {df["iyear"].min():.0f} - {df["iyear"].max():.0f}')
print(f'Total attacks: {len(df):,}')
print(f'Total killed: {df["nkill"].sum():,.0f}')
print(f'Total wounded: {df["nwound"].sum():,.0f}')
print(f'Unique groups: {df["gname"].nunique():,}')
print(f'Countries affected: {df["country_txt"].nunique():,}')

# 1. Attacks over time
fig, ax = plt.subplots(figsize=(14, 6))
yearly = df.groupby('iyear').size()
ax.plot(yearly.index, yearly.values, color='#e74c3c', linewidth=2)
ax.fill_between(yearly.index, yearly.values, alpha=0.15, color='#e74c3c')
ax.set_title('Terrorist Attacks Worldwide (1970-2017)')
ax.set_xlabel('Year')
ax.set_ylabel('Number of Attacks')
ax.annotate(f'Peak: {yearly.max():,} ({yearly.idxmax():.0f})',
            xy=(yearly.idxmax(), yearly.max()),
            xytext=(yearly.idxmax()-10, yearly.max()*0.9),
            arrowprops=dict(arrowstyle='->', color='black'),
            fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/01_attacks_over_time.png', bbox_inches='tight')
plt.close()
print('1/12: Attacks over time done')

# 2. Top 15 most attacked countries
fig, ax = plt.subplots(figsize=(12, 7))
top_countries = df['country_txt'].value_counts().head(15)
bars = ax.barh(range(len(top_countries)), top_countries.values, color='#3498db')
ax.set_yticks(range(len(top_countries)))
ax.set_yticklabels(top_countries.index)
ax.set_xlabel('Number of Attacks')
ax.set_title('Top 15 Most Attacked Countries (1970-2017)')
ax.invert_yaxis()
for i, v in enumerate(top_countries.values):
    ax.text(v + 200, i, f'{v:,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/02_top_countries.png', bbox_inches='tight')
plt.close()
print('2/12: Top countries done')

# 3. Attacks by region
fig, ax = plt.subplots(figsize=(12, 7))
region_counts = df['region_txt'].value_counts()
colors = plt.cm.Reds(np.linspace(0.3, 0.9, len(region_counts)))
bars = ax.barh(range(len(region_counts)), region_counts.values, color=colors)
ax.set_yticks(range(len(region_counts)))
ax.set_yticklabels(region_counts.index)
ax.set_xlabel('Number of Attacks')
ax.set_title('Terrorist Attacks by Region (1970-2017)')
ax.invert_yaxis()
for i, v in enumerate(region_counts.values):
    ax.text(v + 200, i, f'{v:,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/03_attacks_by_region.png', bbox_inches='tight')
plt.close()
print('3/12: Attacks by region done')

# 4. Attack types distribution
fig, ax = plt.subplots(figsize=(12, 7))
attack_types = df['attacktype1_txt'].value_counts().head(10)
colors = plt.cm.Set3(np.linspace(0, 1, len(attack_types)))
wedges, texts, autotexts = ax.pie(attack_types.values, labels=attack_types.index,
                                    autopct='%1.1f%%', colors=colors, pctdistance=0.85)
for t in autotexts:
    t.set_fontsize(8)
ax.set_title('Distribution of Attack Types (Top 10)')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/04_attack_types.png', bbox_inches='tight')
plt.close()
print('4/12: Attack types done')

# 5. Weapon types distribution
fig, ax = plt.subplots(figsize=(12, 7))
weapon_types = df['weaptype1_txt'].value_counts().head(8)
ax.barh(range(len(weapon_types)), weapon_types.values, color='#e67e22')
ax.set_yticks(range(len(weapon_types)))
ax.set_yticklabels(weapon_types.index)
ax.set_xlabel('Number of Attacks')
ax.set_title('Most Used Weapon Types')
ax.invert_yaxis()
for i, v in enumerate(weapon_types.values):
    ax.text(v + 200, i, f'{v:,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/05_weapon_types.png', bbox_inches='tight')
plt.close()
print('5/12: Weapon types done')

# 6. Target types
fig, ax = plt.subplots(figsize=(12, 7))
target_types = df['targtype1_txt'].value_counts().head(10)
ax.barh(range(len(target_types)), target_types.values, color='#9b59b6')
ax.set_yticks(range(len(target_types)))
ax.set_yticklabels(target_types.index)
ax.set_xlabel('Number of Attacks')
ax.set_title('Top 10 Target Types')
ax.invert_yaxis()
for i, v in enumerate(target_types.values):
    ax.text(v + 200, i, f'{v:,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/06_target_types.png', bbox_inches='tight')
plt.close()
print('6/12: Target types done')

# 7. Casualties over time
fig, ax = plt.subplots(figsize=(14, 6))
yearly_cas = df.groupby('iyear')['total_casualties'].sum()
yearly_kill = df.groupby('iyear')['nkill'].sum()
ax.plot(yearly_cas.index, yearly_cas.values, color='#c0392b', linewidth=2, label='Total Casualties')
ax.plot(yearly_kill.index, yearly_kill.values, color='#2c3e50', linewidth=2, label='Killed', linestyle='--')
ax.fill_between(yearly_cas.index, yearly_cas.values, alpha=0.1, color='#c0392b')
ax.set_title('Casualties from Terrorism (1970-2017)')
ax.set_xlabel('Year')
ax.set_ylabel('Count')
ax.legend()
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/07_casualties_over_time.png', bbox_inches='tight')
plt.close()
print('7/12: Casualties over time done')

# 8. Top 15 terrorist groups
fig, ax = plt.subplots(figsize=(12, 7))
top_groups = df[df['gname'] != 'Unknown']['gname'].value_counts().head(15)
ax.barh(range(len(top_groups)), top_groups.values, color='#c0392b')
ax.set_yticks(range(len(top_groups)))
ax.set_yticklabels(top_groups.index)
ax.set_xlabel('Number of Attacks')
ax.set_title('Top 15 Terrorist Groups by Attack Count (Excluding Unknown)')
ax.invert_yaxis()
for i, v in enumerate(top_groups.values):
    ax.text(v + 50, i, f'{v:,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/08_top_groups.png', bbox_inches='tight')
plt.close()
print('8/12: Top groups done')

# 9. Success rate over time
fig, ax = plt.subplots(figsize=(14, 6))
yearly_success = df.groupby('iyear')['success'].mean() * 100
ax.plot(yearly_success.index, yearly_success.values, color='#27ae60', linewidth=2)
ax.fill_between(yearly_success.index, yearly_success.values, alpha=0.1, color='#27ae60')
ax.set_title('Terrorist Attack Success Rate Over Time')
ax.set_xlabel('Year')
ax.set_ylabel('Success Rate (%)')
ax.set_ylim(0, 100)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/09_success_rate.png', bbox_inches='tight')
plt.close()
print('9/12: Success rate done')

# 10. Monthly distribution
fig, ax = plt.subplots(figsize=(12, 6))
monthly = df[df['imonth'].notna()].groupby('imonth').size()
month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
ax.bar(range(1, 13), monthly.values, color='#3498db')
ax.set_xticks(range(1, 13))
ax.set_xticklabels(month_names)
ax.set_xlabel('Month')
ax.set_ylabel('Number of Attacks')
ax.set_title('Terrorist Attacks by Month (All Years Combined)')
for i, v in enumerate(monthly.values):
    ax.text(i+1, v + 200, f'{v:,}', ha='center', fontsize=8)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/10_monthly_distribution.png', bbox_inches='tight')
plt.close()
print('10/12: Monthly distribution done')

# 11. Correlation heatmap
fig, ax = plt.subplots(figsize=(10, 8))
corr_cols = ['iyear', 'nkill', 'nwound', 'total_casualties', 'success', 'suicide', 'property']
corr_matrix = df[corr_cols].corr()
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
            center=0, square=True, linewidths=0.5, ax=ax)
ax.set_title('Correlation Heatmap of Key Variables')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/11_correlation_heatmap.png', bbox_inches='tight')
plt.close()
print('11/12: Correlation heatmap done')

# 12. Fatal vs non-fatal attacks by region
fig, ax = plt.subplots(figsize=(12, 7))
region_fatal = df.groupby('region_txt')['nkill'].sum().sort_values(ascending=False)
region_survive = df.groupby('region_txt')['nwound'].sum().sort_values(ascending=False)
x = np.arange(len(region_fatal))
width = 0.35
ax.bar(x - width/2, region_fatal.values, width, label='Killed', color='#c0392b')
ax.bar(x + width/2, region_survive.reindex(region_fatal.index).values, width, label='Wounded', color='#f39c12')
ax.set_xticks(x)
ax.set_xticklabels(region_fatal.index, rotation=45, ha='right')
ax.set_ylabel('Count')
ax.set_title('Fatalities vs Wounded by Region')
ax.legend()
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/12_fatal_vs_wounded.png', bbox_inches='tight')
plt.close()
print('12/12: Fatal vs wounded done')

print(f'\nAll 12 visualizations saved to {OUTPUT_DIR}/')
print('Done!')
