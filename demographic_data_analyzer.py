import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('/workspaces/boilerplate-demographic-data-analyzer/adult.data.csv',na_values=['?'])
    
    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = pd.Series(df['race'].value_counts(),index=df['race'].unique())

    # What is the average age of men?
    average_age_men = round(float(df[df['sex'].str.strip()=='Male']['age'].mean()),1)

    # What is the percentage of people who have a Bachelor's degree?
    bachelors_count=df[df['education'].str.strip( )== 'Bachelors'].value_counts().sum()
    total_count=df['education'].value_counts().sum()
    percentage_bachelors =round(float(bachelors_count/total_count*100),1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?

    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    higher_education = int(df[df['education'].str.strip().isin(['Bachelors', 'Masters', 'Doctorate'])].value_counts().sum())
    lower_education = int(df[~df['education'].str.strip().isin(['Bachelors', 'Masters', 'Doctorate'])].value_counts().sum())

    # percentage with salary >50K
    higher_education_rich = round(float(df[df['education'].str.strip().isin(['Bachelors', 'Masters', 'Doctorate']) & (df['salary'].str.strip() == '>50K')].shape[0] / higher_education * 100), 1)
    lower_education_rich = round(float(df[~df['education'].str.strip().isin(['Bachelors', 'Masters', 'Doctorate']) & (df['salary'].str.strip() == '>50K')].shape[0] / lower_education * 100),1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?

    rich_percentage = df[(df['hours-per-week'] == min_work_hours) & (df['salary'].str.strip() == '>50K')].shape[0]

    # What country has the highest percentage of people that earn >50K?
    country_counts=df['native-country'].str.strip().value_counts()
    rich_country_counts=df[df['salary'].str.strip()=='>50K']['native-country'].str.strip().value_counts()
    country_rich_percentage=(rich_country_counts / country_counts * 100).dropna()
    highest_earning_country = country_rich_percentage.idxmax()
    highest_earning_country_percentage = round(float(country_rich_percentage.max()), 1)

    # Identify the most popular occupation for those who earn >50K in India.
    highest_IN_occupation = df[(df['salary'].str.strip() == '>50K') & (df['native-country'].str.strip() == 'India')]['occupation'].str.strip().value_counts()
    total_occupation=df['occupation'].str.strip().value_counts()
    top_IN_occupation = (highest_IN_occupation/total_occupation*100).idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
