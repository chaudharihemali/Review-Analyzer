review=input("Enter customer review: ").lower()
print("\n====REVIEW ANALYSIS=====")
print("Total Characters: ",len(review))
good_count=review.count("good")
bad_count=review.count("bad")
print("Good Count: ",good_count)
print("Bad Count: ",bad_count)
if "excellent" in review:
    print("Excellent Mentioned: Yes")
else:
    print("Excellent Mentioned:No")
if (good_count > 0 or "excellent" in review) and bad_count == 0:
    print("Final Result: POSITIVE REVIEW")
elif bad_count>0 and good_count==0 and "excellent" not in review:
      print("Final Result: NEGATIVE REVIEW")
elif (good_count > 0 or "excellent" in review) and bad_count > 0:
    print("Final Result: MIXED REVIEW")
else:
    print("Final Result: NEUTRAL REVIEW")