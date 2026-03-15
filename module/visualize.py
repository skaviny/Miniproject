import matplotlib.pyplot as plt
from module import analysis

def dashboard_plt():
    product_revenue = analysis.revenue_by_product()
    category_revenue = analysis.revenue_by_category()
    city_revenue = analysis.revenue_by_city()
    quantity_data = analysis.quantity_by_product()

    
    plt.figure(figsize=(15, 10))
    plt.suptitle("E-Commerce Sales Dashboard", fontsize=18)

    
    plt.subplot(2, 2, 1)
    plt.bar(product_revenue.index, product_revenue.values, color="skyblue")
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")


    
    plt.subplot(2, 2, 2)
    plt.pie(category_revenue.values, labels=category_revenue.index, autopct="%1.1f%%", colors=["gold", "lightgreen"])
    plt.title("Revenue by Category")

    
    plt.subplot(2, 2, 3)
    plt.bar(city_revenue.index, city_revenue.values, color="orange")
    plt.title("Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Revenue")



    plt.subplot(2, 2, 4)
    plt.bar(quantity_data.index, quantity_data.values, color="purple")
    plt.title("Quantity Sold per Product")
    plt.xlabel("Product")
    plt.ylabel("Quantity")


    plt.tight_layout() 
    plt.show()