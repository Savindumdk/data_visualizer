"""
Graph Visualizer 2.0
A multi-agent system for data analysis and visualization using LangGraph.
"""
import pandas as pd
from state import create_empty_state
from graph import create_graph_workflow


def main():
    """Main entry point for the Graph Visualizer application."""
    
    print("=" * 60)
    print("🚀 Graph Visualizer 2.0 - Multi-Agent System")
    print("=" * 60)
    
    # Load sample dataset
    try:
        df = pd.read_csv("sample_data.csv")
        print(f"\n✓ Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")
        print(f"  Columns: {', '.join(df.columns.tolist())}")
    except FileNotFoundError:
        print("\n⚠️  Warning: sample_data.csv not found. Running without dataset.")
        df = None
    
    # Create the workflow graph
    print("\n📊 Initializing workflow graph...")
    workflow = create_graph_workflow()
    print("✓ Workflow graph compiled successfully")
    
    # Example queries to demonstrate the system
    example_queries = [
        "Show me a bar chart of sales by region and provide insights",
        "What are the trends in the dataset?",
        "Find correlations between numeric columns",
        "Give me insights about the dataset",
    ]
    
    print("\n" + "=" * 60)
    print("📝 Running Example Queries")
    print("=" * 60)
    
    for i, query in enumerate(example_queries[:1], 1):  # Run first query by default
        print(f"\n🔹 Query {i}: {query}")
        print("-" * 60)
        
        # Create state
        state = create_empty_state()
        state["user_input"] = query
        state["dataset"] = df
        
        # Execute the workflow
        try:
            result = workflow.invoke(state)
            
            # Display results
            if result.get("response"):
                print("\n📄 Response:")
                print(result["response"])
            
            if result.get("error"):
                print(f"\n⚠️  Error: {result['error']}")
            
        except Exception as e:
            print(f"\n❌ Execution error: {str(e)}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("💡 Interactive Mode")
    print("=" * 60)
    print("\nYou can now query the dataset interactively.")
    print("Type 'quit' or 'exit' to stop.\n")
    
    # Interactive loop
    while True:
        try:
            user_query = input("📝 Your query: ").strip()
            
            if user_query.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            if not user_query:
                continue
            
            # Create state
            state = create_empty_state()
            state["user_input"] = user_query
            state["dataset"] = df
            
            # Execute workflow
            print("\n⏳ Processing...")
            result = workflow.invoke(state)
            
            # Display results
            if result.get("response"):
                print("\n" + "=" * 60)
                print(result["response"])
                print("=" * 60)
            
            if result.get("error"):
                print(f"\n⚠️  Error: {result['error']}")
            
            print()  # Blank line for readability
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()