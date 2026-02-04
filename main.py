
from sales_analyzer.analyzer import SalesAnalyzer

analyzer = SalesAnalyzer("data/raw/sales_data.csv")
analyzer.clean_data()
print(analyzer.basic_stats())
analyzer.visualize()
