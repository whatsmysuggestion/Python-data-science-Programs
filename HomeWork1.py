import random
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

test_data=[0,0,0,0,0,0] #this will keep track of the results
n=int(input("Enter number: ")) #asking user to input number of times
for i in range(n):
    result=random.randint(1,6)
    test_data[result-1]=test_data[result-1]+1
for i in range(0,6):
    print("number of ", i+1, "'s:", test_data[i])

test_data1=[0,0,0,0,0,0]
results=[1,1,1,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6,6,6] #Given Wieghted probabilities
for i in range(n):
    index= random.randint(0,19) #since we have 20 outcomes in the results.
    result= results[index]
    test_data1[result-1]=test_data1[result-1]+1
for i in range(0,6):
    print("number of ", i+1, "'s:", test_data1[i])
df1 = pd.DataFrame(test_data, columns=['Fair'])

df2 = pd.DataFrame(test_data1, columns=['Biased'])

combined = pd.merge(df1,df2, left_index =True, right_index = True)
combined.index = combined.index+1
#combined

plt.figure(figsize = (10,5))
fig = sns.countplot(x= 'Fair', data = combined, palette = 'rainbow')
fig.set_title("Outcomes of Fair Die")
plt.xlabel('Occurence')
plt.show()


plt.figure(figsize = (10,5))
fig = sns.countplot(x= 'Biased', data = combined, palette = 'rainbow')
fig.set_title("Outcomes of Biased Die")
plt.xlabel('Occurence')
plt.show()


combined.plot.bar(stacked = False)
combined.plot.hist(bins=15, alpha=0.5)
plt.ylabel('Count')
plt.title("Comparision")
plt.show()



