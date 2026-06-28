cr_score = int(input("enter credit score :"))

if cr_score >= 300 and cr_score<580:
    print("POOR")

elif cr_score >= 580 and cr_score<670:
    print("FAIR")

elif cr_score >=670 and  cr_score<740:
    print("GOOD")

elif cr_score>=740 and cr_score <=800:
    print("VERY GOOD")

elif cr_score>=800 and cr_score <=850:
    print("EXELLENT")

else:
    print("INVALID CREDIT SCORE")
