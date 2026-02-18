import pandas as pd
# I looked up the distance from NYC to Key West to know how many miles this journey takes, which is why the total is 1500.
Data_for_DataFrame = {'Day': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24], 
                      'Miles_Ridden': [50, 40, 80, 60, 45, 36, 48, 47, 46, 68, 72, 64, 78, 57, 53, 75, 82, 71, 63, 85, 86, 73, 67, 54]
}
Distance = pd.DataFrame(Data_for_DataFrame)

Distance['Cumulative_Distance'] = Distance['Miles_Ridden'].cumsum()

print(Distance)

