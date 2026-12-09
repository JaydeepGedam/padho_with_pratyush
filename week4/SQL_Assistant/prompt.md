i want to build an SQL Assistant using langgraph, so the architecture will be as follows:
1. User will give query/text in natural language (e.g select top 5 employees with highest salary)
2. we will pass this text to LLM to generate a valid sql query.(node : generate_sql)
3. here there can 2 scenarios i.e Valid or Invalid, we will have (node: validate_sql) to check the validation. 
4. if query is invalid then we will send it to (node: correct_sql), this can happen maximum 2 times.
5. Routing or conditional node should decide whether to execute correct_sql node or terminate. 
5. if query is valid then we will send it to (node: execute_sql) which will execute the query.
6. then we will have a (node: format_response) to show the results from db in user readable format.
7. atlast we will have a finish node

for llm use groq and use "openai/gpt-oss-120b" model. all the keys are already present in .env file.

Create a company db with 3 tables as Employee, Department and Projects with some sample data.

Constraints:
1. Allow only select queries
2. Reject Insert, update, delete, dropd, alter and other write operations
3. use read-only SQLite connection
4. set 3 max correction attempts
5. dont execute a query that failed a validation
6. handle sql errors gracefully.

if you have any open questions please ask before implementing and keep the code minimal and dont overengineer.
