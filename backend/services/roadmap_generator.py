ROADMAP = {
    "python": "Learn Python fundamentals, functions, OOP and build a small project.",
    "java": "Learn Java basics, OOP, collections and exception handling.",
    "javascript": "Learn JavaScript fundamentals, DOM, ES6 and asynchronous programming.",
    "react": "Learn React components, props, state, hooks and API integration.",
    "html": "Learn HTML5 structure, forms, semantic elements and accessibility.",
    "css": "Learn CSS layouts, Flexbox, Grid and responsive design.",
    "flask": "Learn Flask routing, APIs, request handling and backend development.",
    "django": "Learn Django models, views, URLs, templates and REST APIs.",
    "sql": "Learn SQL queries, joins, subqueries, grouping and database design.",
    "mysql": "Learn MySQL database creation, queries, joins and optimization.",
    "postgresql": "Learn PostgreSQL, relational databases, queries and indexing.",
    "mongodb": "Learn MongoDB collections, documents, queries and CRUD operations.",
    "docker": "Learn Docker images, containers, Dockerfiles and container deployment.",
    "git": "Learn Git commands, branching, merging and collaborative workflows.",
    "github": "Learn GitHub repositories, pull requests, issues and collaboration.",
    "rest api": "Learn REST API principles, HTTP methods, JSON and API testing.",
    "api": "Learn API fundamentals, HTTP methods, JSON and API integration.",
    "testing": "Learn unit testing, test cases, debugging and automated testing.",
    "machine learning": "Learn ML fundamentals, data preprocessing, model training and evaluation.",
    "data analysis": "Learn data cleaning, visualization, statistics and analysis using Python."
}


def generate_roadmap(missing_skills):
    roadmap = []

    for week, skill in enumerate(missing_skills, start=1):
        description = ROADMAP.get(
            skill,
            f"Learn the fundamentals of {skill} and complete a practical project."
        )

        roadmap.append({
            "week": week,
            "skill": skill,
            "task": description
        })

    return roadmap