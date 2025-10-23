"""
DSPy signatures for resume tailoring.
Each signature handles a specific section of the resume rewriting process.
"""

import dspy


class TailorProfessionalSummary(dspy.Signature):
    """
    Rewrite a professional summary to align with a specific job description.
    The rewritten summary should emphasize relevant skills and experiences while remaining truthful.
    Keep the tone professional and concise (2-4 sentences).
    """

    job_description = dspy.InputField(desc="The job description to tailor the resume for")
    original_summary = dspy.InputField(desc="The original professional summary from the candidate's resume")
    candidate_experience = dspy.InputField(desc="Full context of candidate's work experience and skills")

    tailored_summary = dspy.OutputField(desc="The rewritten professional summary tailored to the job description")


class TailorWorkExperienceBullet(dspy.Signature):
    """
    Rewrite a single work experience bullet point to emphasize aspects relevant to the job description.
    Keep the content truthful - only reframe or emphasize existing accomplishments differently.
    Maintain metrics and specific achievements. Keep it concise and impactful.
    """

    job_description = dspy.InputField(desc="The job description to tailor the resume for")
    original_bullet = dspy.InputField(desc="The original responsibility/achievement bullet point")
    job_context = dspy.InputField(desc="Context about the job where this bullet point occurred (company, role, dates)")
    relevant_skills = dspy.InputField(desc="Key skills and requirements from the job description")

    tailored_bullet = dspy.OutputField(desc="The rewritten bullet point emphasizing relevant aspects for the target job")


class TailorSkills(dspy.Signature):
    """
    Reorder and emphasize skills to match the job description priorities.
    Only include skills the candidate actually has. Prioritize skills mentioned in the job description.
    Return the skills organized by category.
    """

    job_description = dspy.InputField(desc="The job description to tailor the resume for")
    candidate_skills = dspy.InputField(desc="All skills the candidate possesses, organized by category")

    prioritized_skills = dspy.OutputField(desc="Skills reorganized to emphasize those most relevant to the job, in JSON format with categories: languages, frameworks, tools, other")


class TailorProjectDescription(dspy.Signature):
    """
    Rewrite a project description to highlight aspects relevant to the job description.
    Keep the description truthful but emphasize relevant technologies and achievements.
    Maintain the project's core purpose while adjusting the framing.
    """

    job_description = dspy.InputField(desc="The job description to tailor the resume for")
    project_name = dspy.InputField(desc="Name of the project")
    original_description = dspy.InputField(desc="Original project description")
    project_technologies = dspy.InputField(desc="Technologies used in the project")
    original_highlights = dspy.InputField(desc="Original project highlights/achievements")

    tailored_description = dspy.OutputField(desc="Rewritten project description emphasizing relevant aspects")
    tailored_highlights = dspy.OutputField(desc="Rewritten project highlights as a JSON array of strings")
