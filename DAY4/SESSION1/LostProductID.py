#Jay is working for a software company that provides a backend system to track inventory in a
#large-scale automated warehouse. The warehouse logs every incoming item using a unique
#product ID string.
#Occasionally, due to an intermittent synchronization bug in the data entry pipeline, duplicate
#product IDs are recorded sequentially or non-sequentially in the system log. When a duplication
#error occurs, it causes a corresponding loss of processing state for unique tracking numbers.
#Specifically, any product ID that appears exactly once in the log is considered fully registered,
#whereas IDs that have duplicate entries indicate a system collision where tracking
#synchronization was broken.
#Given an array of strings productIds representing the chronological entry log from the
#warehouse, return a set containing all the lost product IDs. A lost product ID is defined as an item
#ID that exists in the log but has no corresponding unique registration because it was corrupted
#by duplication bugs (i.e., it appears more than once in the log).
#Example 1:
#Input:
#productIds = ["101", "102", "103", "104", "102", "105", "106", "103"]
#Output:
#{"101", "104", "105", "106"}
#Explanation:
#The product IDs "102" and "103" appear multiple times in the entry list due to the synchronization
#bug. The unique tracking list without duplicates would ideally contain {"101", "102", "103", "104",
#"105", "106"}. The duplicate IDs are {"102", "103"}. Using the set difference between all unique
#entries and the duplicate entries yields the lost product IDs that were unaffected by the
#duplicates: {"101", "104", "105", "106"}.


productIds = input("Enter product IDs: ").split()

all_ids = set(productIds)
duplicates = set()

for pid in productIds:
    if productIds.count(pid) > 1:
        duplicates.add(pid)

lost_ids = all_ids - duplicates

print("Lost Product IDs:", lost_ids)
 

 # SOME MISTAKES IS THEIR PLEASE CHECK IT