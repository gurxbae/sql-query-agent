import os
import sys
from tabulate import tabulate
from agent.executor import load_csv_to_db, get_schema, execute_sql
from agent.generator import generate_sql
from agent.debugger import debug_sql, validate_results

MAX_RETRIES = 3

def main():
    print("=" * 55)
    print("   SQL Query Generator & Debugger Agent")
    print("=" * 55)

    # Step 1 - Load CSV
    print("\n[1/4] Loading sales data...")
    csv_path = "train.csv"
    if not os.path.exists(csv_path):
        csv_path = input("Enter path to your CSV file: ").strip()
    
    columns = load_csv_to_db(csv_path)
    print(f"      Columns: {', '.join(columns)}")

    # Step 2 - Get schema
    print("\n[2/4] Reading schema...")
    schema = get_schema()
    print(schema)

    # Step 3 - Get question
    print("=" * 55)
    print("Examples:")
    print("  - What is the total sales by region?")
    print("  - Who are the top 10 customers by revenue?")
    print("  - What is the average order value per category?")
    print("  - How many orders were placed each year?")
    print("=" * 55)
    question = input("\nAsk a question: ").strip()

    if not question:
        print("No question entered. Exiting.")
        sys.exit(1)

    # Step 4 - Agentic loop: generate → run → validate → debug → retry
    print("\n[3/4] Generating SQL query...")
    sql = generate_sql(question, schema)
    print(f"\n Generated SQL:\n{sql}")

    success = False
    attempts = 0

    while not success and attempts < MAX_RETRIES:
        attempts += 1
        print(f"\n Running query (attempt {attempts}/{MAX_RETRIES})...")
        result, data = execute_sql(sql)

        if result:
            formatted = tabulate(data.head(20), headers="keys",
                                 tablefmt="grid", showindex=False)

            # Validate results
            print("      Validating results...")
            is_valid, issue, fix = validate_results(question, sql, formatted)

            if is_valid:
                success = True
                print("      Results validated successfully!")
                print(f"\n Query Results:\n{formatted}")
            else:
                print(f"      Validation failed: {issue}")
                if fix != "none" and attempts < MAX_RETRIES:
                    print(f"\n[Debugger] Applying fix...")
                    sql = fix
                    print(f" Fixed SQL:\n{sql}")
                else:
                    success = True
                    print("      Showing best available results.")
                    print(f"\n Query Results:\n{formatted}")
        else:
            print(f"      Query failed: {data}")
            if attempts < MAX_RETRIES:
                print(f"\n[Debugger] Attempting to fix query...")
                sql = debug_sql(question, schema, sql, data)
                print(f" Fixed SQL:\n{sql}")
            else:
                print("\n Max retries reached. Could not fix the query.")
                sys.exit(1)

    print("\n" + "=" * 55)
    print("   Query completed successfully!")
    print("=" * 55)
    print(f"\n Final SQL used:\n{sql}")

if __name__ == "__main__":
    main()