import pandas as pd

def calculate_demographic_data(print_data=True):
    # Data ko direct link se load kar rahe hain taaki csv upload na karni pade
    url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-demographic-data-analyzer/main/adult.data.csv"
    df = pd.read_csv(url)

    # 1. Race Count
    race_count = df["race"].value_counts()

    # 2. Average Age of Men
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # 3. Percentage Bachelors
    total_people = len(df)
    bachelors_count = len(df[df["education"] == "Bachelors"])
    percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

    # 4. Higher Education Rich
    higher_education = df[df["education"].isin(["Bachelors", "Masters", "Doctorate"])]
    higher_education_rich = higher_education[higher_education["salary"] == ">50K"]
    higher_education_rich_percentage = round((len(higher_education_rich) / len(higher_education)) * 100, 1)

    # 5. Lower Education Rich
    lower_education = df[~df["education"].isin(["Bachelors", "Masters", "Doctorate"])]
    lower_education_rich = lower_education[lower_education["salary"] == ">50K"]
    lower_education_rich_percentage = round((len(lower_education_rich) / len(lower_education)) * 100, 1)

    # 6. Min Work Hours
    min_work_hours = df["hours-per-week"].min()

    # 7. Rich Percentage of Min Workers
    num_min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_percentage = round((len(num_min_workers[num_min_workers["salary"] == ">50K"]) / len(num_min_workers)) * 100, 1)

    # 8. Highest Earning Country
    country_counts = df["native-country"].value_counts()
    country_rich_counts = df[df["salary"] == ">50K"]["native-country"].value_counts()
    country_rich_percentages = (country_rich_counts / country_counts * 100).fillna(0)
    highest_earning_country = country_rich_percentages.idxmax()
    highest_earning_country_percentage = round(country_rich_percentages.max(), 1)

    # 9. Top Occupation in India
    india_rich = df[(df["native-country"] == "India") & (df["salary"] == ">50K")]
    top_IN_occupation = india_rich["occupation"].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich_percentage}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich_percentage}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich_percentage": higher_education_rich_percentage,
        "lower_education_rich_percentage": lower_education_rich_percentage,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }