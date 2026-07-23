def stock_portfolio():
    # 1. Predefined stock prices (Hardcoded Dictionary)
    stock_prices = {
        "AAPL": 180,   # Apple
        "TSLA": 250,   # Tesla
        "MSFT": 420,   # Microsoft
        "AMZN": 175    # Amazon
    }
    
    print("--- Welcome to CodeAlpha Stock Portfolio Tracker ---")
    print("Available Stocks in our system:")
    for stock, price in stock_prices.items():
        print(f"- {stock}: ${price}")
    print("-" * 50)
    
    total_portfolio_value = 0
    user_portfolio = []

    while True:
        # User se stock ka naam lena
        stock_name = input("\nEnter Stock Name (e.g., AAPL) or type 'exit' to calculate total: ").upper().strip()
        
        if stock_name == 'EXIT':
            break
            
        # Check karna ke stock humari list mein hai ya nahi
        if stock_name in stock_prices:
            try:
                # User se quantity (kitne shares hain) poochna
                quantity = int(input(f"Enter quantity for {stock_name}: "))
                
                if quantity <= 0:
                    print("Quantity 0 se zyada honi chahiye!")
                    continue
                
                # Price calculate karna
                price_per_share = stock_prices[stock_name]
                total_cost = quantity * price_per_share
                
                # Portfolio value mein add karna
                total_portfolio_value += total_cost
                
                # Record save karna
                user_portfolio.append({
                    "stock": stock_name,
                    "quantity": quantity,
                    "price": price_per_share,
                    "total": total_cost
                })
                print(f"Added: {quantity} shares of {stock_name} (${total_cost})")
                
            except ValueError:
                print("Maazrat! Sirf numbers (ginti) enter karein.")
        else:
            print("Yeh stock humare system mein nahi hai. Meharbani kar ke list mein se choose karein.")

    # --- FINAL DISPLAY & REPORT ---
    print("\n" + "="*40)
    print("YOUR STOCK PORTFOLIO SUMMARY")
    print("="*40)
    
    for item in user_portfolio:
        print(f"{item['stock']}: {item['quantity']} Shares x ${item['price']} = ${item['total']}")
        
    print("-" * 40)
    print(f"TOTAL INVESTMENT VALUE: ${total_portfolio_value}")
    print("="*40)

if __name__ == "__main__":
    stock_portfolio()