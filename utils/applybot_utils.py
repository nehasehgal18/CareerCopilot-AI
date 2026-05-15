def generate_hr_email(
    company,
    role,
    skills
):

    email = f'''
Subject: Application for {role}

Dear Hiring Team,

I am interested in applying for the {role} role at {company}.

My skills include:
{", ".join(skills)}

I would love to contribute to your organization.

Regards,
Neha Sehgal
'''

    return email