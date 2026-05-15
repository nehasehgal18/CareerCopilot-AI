ROLE_SKILLS = {

    "data analyst": [
        "python",
        "sql",
        "excel",
        "power bi",
        "tableau",
        "statistics",
        "pandas"
    ],

    "data scientist": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "nlp",
        "sql",
        "pytorch"
    ],

    "data engineer": [
        "spark",
        "airflow",
        "snowflake",
        "kafka",
        "aws",
        "docker",
        "sql"
    ],

    "ai engineer": [
        "llm",
        "langchain",
        "rag",
        "transformers",
        "vector database",
        "python",
        "huggingface"
    ],

    "software developer": [
        "python",
        "java",
        "c++",
        "git",
        "sql",
        "javascript",
        "react",
        "node.js"
    ],
    "python developer": [
    "python",
    "django",
    "flask",
    "fastapi",
    "sql",
    "git",
    "rest api",
    "pandas",
    "oop",
    "debugging"
],

"backend developer": [
    "python",
    "java",
    "node.js",
    "sql",
    "mongodb",
    "api",
    "docker",
    "redis",
    "fastapi",
    "system design"
],

"frontend developer": [
    "html",
    "css",
    "javascript",
    "react",
    "typescript",
    "redux",
    "bootstrap",
    "tailwind",
    "ui/ux",
    "responsive design"
],

"cloud engineer": [
    "aws",
    "azure",
    "gcp",
    "docker",
    "kubernetes",
    "terraform",
    "linux",
    "networking",
    "cloud security",
    "devops"
],

"devops engineer": [
    "docker",
    "kubernetes",
    "jenkins",
    "terraform",
    "aws",
    "linux",
    "ci/cd",
    "ansible",
    "monitoring",
    "shell scripting"
],

"ml engineer": [
    "python",
    "machine learning",
    "tensorflow",
    "pytorch",
    "scikit-learn",
    "deep learning",
    "mlops",
    "feature engineering",
    "data preprocessing",
    "deployment"
],

"full stack developer": [
    "html",
    "css",
    "javascript",
    "react",
    "node.js",
    "mongodb",
    "sql",
    "api",
    "git",
    "docker"
],

"business analyst": [
    "excel",
    "sql",
    "power bi",
    "tableau",
    "communication",
    "data visualization",
    "requirement gathering",
    "analytics",
    "reporting",
    "stakeholder management"
],

"machine learning engineer": [
    "python",
    "machine learning",
    "tensorflow",
    "pytorch",
    "scikit-learn",
    "deep learning",
    "nlp",
    "mlops",
    "deployment",
    "feature engineering"
],

"genai engineer": [
    "llm",
    "langchain",
    "rag",
    "transformers",
    "prompt engineering",
    "vector database",
    "huggingface",
    "python",
    "faiss",
    "openai api"
]
}


def get_role_skills(role):

    role = role.lower().strip()

    return ROLE_SKILLS.get(role, [])