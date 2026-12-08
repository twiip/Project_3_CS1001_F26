from data import CountyDemographics
import build_data

data = build_data.get_data()

print(data[0].ethnicities.keys())

def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total += county.population['2014 Population']
    return total

def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:

    result = []
    
    for county in counties:
        if county.state[:2] == state:
            result.append(county)

    return result

def population_by_education(counties: list[CountyDemographics], key: str) -> float:

    totalpop = 0

    if counties[0].education.get(key, 0) == 0:

        return totalpop

    for county in counties:
        totalpop += (county.education[key]/100) * county.population['2014 Population']

    return totalpop

def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:

    totalpop = 0

    if counties[0].ethnicities.get(key, 0) == 0:

        return totalpop

    for county in counties:
        totalpop += (county.ethnicities[key]/100) * county.population['2014 Population']

    return totalpop

def population_below_poverty_level(counties: list[CountyDemographics]) -> float:

    totalpop = 0

    for county in counties:
        totalpop += (county.income['Persons Below Poverty Level']/100) * county.population['2014 Population']

    return totalpop

def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    total = population_total(counties)

    if total == 0:
        return 0

    return (population_by_education(counties, key)/total) * 100


def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total = population_total(counties)

    if total == 0:
        return 0

    return (population_by_ethnicity(counties, key)/total) * 100


def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = population_total(counties)

    if total == 0:
        return 0

    return (population_below_poverty_level(counties)/total) * 100
    
# Returns counties with an education percentage above the threshold.
def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if key in county.education:
            if county.education[key] > threshold:
                result.append(county)

    return result


# Returns counties with an education percentage below the threshold.
def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if key in county.education:
            if county.education[key] < threshold:
                result.append(county)

    return result


# Returns counties with an ethnicity percentage above the threshold.
def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] > threshold:
                result.append(county)

    return result


def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] < threshold:
                result.append(county)

    return result


def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if county.income['Persons Below Poverty Level'] > threshold:
            result.append(county)

    return result


def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []

    for county in counties:
        if county.income['Persons Below Poverty Level'] < threshold:
            result.append(county)

    return result