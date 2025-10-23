#!/usr/bin/env python3
"""
Resume Tailor - Automatically tailor your resume to specific job descriptions using DSPy.

Usage:
    python tailor_resume.py "job_description.txt"

    Or pass job description directly:
    python tailor_resume.py --text "Your job description here..."
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Any

import dspy
from jinja2 import Template

from resume_signatures import (
    TailorProfessionalSummary,
    TailorWorkExperienceBullet,
    TailorSkills,
    TailorProjectDescription,
)


class ResumeTailor:
    """Main class for tailoring resumes to job descriptions."""

    def __init__(self, experience_file: str = "experience.json"):
        """
        Initialize the resume tailor.

        Args:
            experience_file: Path to the JSON file containing candidate experience
        """
        self.experience_file = experience_file
        self.experience_data = self._load_experience()

        # Initialize DSPy modules with Chain of Thought
        self.summary_tailor = dspy.ChainOfThought(TailorProfessionalSummary)
        self.bullet_tailor = dspy.ChainOfThought(TailorWorkExperienceBullet)
        self.skills_tailor = dspy.ChainOfThought(TailorSkills)
        self.project_tailor = dspy.ChainOfThought(TailorProjectDescription)

    def _load_experience(self) -> Dict[str, Any]:
        """Load candidate experience from JSON file."""
        with open(self.experience_file, "r") as f:
            return json.load(f)

    def _extract_key_requirements(self, job_description: str) -> str:
        """
        Extract key skills and requirements from job description.
        This is a simple extraction; could be enhanced with another DSPy signature.
        """
        # For now, just return relevant keywords
        # In a more sophisticated version, we could use another DSPy module here
        return job_description[:500]  # First 500 chars as context

    def tailor_professional_summary(self, job_description: str) -> str:
        """Tailor the professional summary to the job description."""
        print("📝 Tailoring professional summary...")

        # Create context from full experience
        experience_context = json.dumps(
            {
                "work_experience": self.experience_data["work_experience"],
                "skills": self.experience_data["skills"],
            }
        )

        result = self.summary_tailor(
            job_description=job_description,
            original_summary=self.experience_data["professional_summary"],
            candidate_experience=experience_context,
        )

        return result.tailored_summary

    def tailor_work_experience(self, job_description: str) -> List[Dict[str, Any]]:
        """Tailor work experience bullet points to the job description."""
        print("💼 Tailoring work experience...")

        relevant_skills = self._extract_key_requirements(job_description)
        tailored_experience = []

        for job in self.experience_data["work_experience"]:
            print(f"   → Processing {job['company']}...")

            job_context = f"{job['position']} at {job['company']} ({job['start_date']} - {job['end_date']})"

            tailored_bullets = []
            for bullet in job["responsibilities"]:
                result = self.bullet_tailor(
                    job_description=job_description,
                    original_bullet=bullet,
                    job_context=job_context,
                    relevant_skills=relevant_skills,
                )
                tailored_bullets.append(result.tailored_bullet)

            tailored_job = job.copy()
            tailored_job["responsibilities"] = tailored_bullets
            tailored_experience.append(tailored_job)

        return tailored_experience

    def tailor_skills(self, job_description: str) -> Dict[str, List[str]]:
        """Tailor and prioritize skills based on job description."""
        print("🔧 Prioritizing skills...")

        candidate_skills = json.dumps(self.experience_data["skills"])

        result = self.skills_tailor(
            job_description=job_description,
            candidate_skills=candidate_skills,
        )

        # Parse the JSON response
        try:
            prioritized = json.loads(result.prioritized_skills)
            return prioritized
        except json.JSONDecodeError:
            # Fallback to original skills if parsing fails
            print("   ⚠️  Warning: Could not parse prioritized skills, using original order")
            return self.experience_data["skills"]

    def tailor_projects(self, job_description: str) -> List[Dict[str, Any]]:
        """Tailor project descriptions to the job description."""
        if "projects" not in self.experience_data or not self.experience_data["projects"]:
            return []

        print("🚀 Tailoring projects...")

        tailored_projects = []
        for project in self.experience_data["projects"]:
            print(f"   → Processing {project['name']}...")

            result = self.project_tailor(
                job_description=job_description,
                project_name=project["name"],
                original_description=project["description"],
                project_technologies=", ".join(project["technologies"]),
                original_highlights=json.dumps(project.get("highlights", [])),
            )

            tailored_project = project.copy()
            tailored_project["description"] = result.tailored_description

            # Parse highlights
            try:
                tailored_project["highlights"] = json.loads(result.tailored_highlights)
            except json.JSONDecodeError:
                tailored_project["highlights"] = project.get("highlights", [])

            tailored_projects.append(tailored_project)

        return tailored_projects

    def generate_tailored_resume(
        self, job_description: str, output_file: str = "tailored_resume.html"
    ) -> str:
        """
        Generate a complete tailored resume for the given job description.

        Args:
            job_description: The job description text to tailor for
            output_file: Output HTML file path

        Returns:
            Path to the generated HTML file
        """
        print(f"\n🎯 Tailoring resume to job description...\n")

        # Tailor each section
        tailored_summary = self.tailor_professional_summary(job_description)
        tailored_experience = self.tailor_work_experience(job_description)
        tailored_skills = self.tailor_skills(job_description)
        tailored_projects = self.tailor_projects(job_description)

        # Prepare template data
        template_data = {
            "name": self.experience_data["personal_info"]["name"],
            "email": self.experience_data["personal_info"]["email"],
            "phone": self.experience_data["personal_info"]["phone"],
            "location": self.experience_data["personal_info"]["location"],
            "linkedin": self.experience_data["personal_info"].get("linkedin"),
            "github": self.experience_data["personal_info"].get("github"),
            "website": self.experience_data["personal_info"].get("website"),
            "professional_summary": tailored_summary,
            "work_experience": tailored_experience,
            "skills": tailored_skills,
            "education": self.experience_data["education"],
            "projects": tailored_projects,
            "certifications": self.experience_data.get("certifications", []),
        }

        # Load and render template
        print("\n📄 Generating HTML resume...")
        with open("resume_template.html", "r") as f:
            template = Template(f.read())

        html_output = template.render(**template_data)

        # Write output
        with open(output_file, "w") as f:
            f.write(html_output)

        print(f"\n✅ Tailored resume generated: {output_file}\n")
        return output_file


def setup_groq_llm(api_key: str = None, model: str = "openai/gpt-oss-120b"):
    """
    Configure DSPy to use Groq as the LLM provider.

    Args:
        api_key: Groq API key (if None, will look for GROQ_API_KEY env variable)
        model: Groq model to use (default: openai/gpt-oss-120b)
    """
    if api_key is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "Groq API key not found. Set GROQ_API_KEY environment variable or pass api_key parameter."
            )

    # Configure Groq as the LM using dspy.LM
    groq_lm = dspy.LM(
        model=f"groq/{model}",
        api_key=api_key,
        max_tokens=2000,
    )

    dspy.settings.configure(lm=groq_lm)
    print(f"🤖 Configured DSPy to use Groq ({model})\n")


def main():
    """Main entry point for the resume tailor CLI."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python tailor_resume.py <job_description_file>")
        print("  python tailor_resume.py --text 'job description text'")
        print("\nMake sure to set GROQ_API_KEY environment variable with your Groq API key.")
        sys.exit(1)

    # Read job description
    if sys.argv[1] == "--text":
        job_description = " ".join(sys.argv[2:])
    else:
        job_desc_file = sys.argv[1]
        if not os.path.exists(job_desc_file):
            print(f"Error: File '{job_desc_file}' not found.")
            sys.exit(1)
        with open(job_desc_file, "r") as f:
            job_description = f.read()

    # Setup Groq
    try:
        setup_groq_llm()
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    # Initialize tailor and generate resume
    tailor = ResumeTailor()
    output_file = tailor.generate_tailored_resume(job_description)

    print(f"Open the resume with: open {output_file}")


if __name__ == "__main__":
    main()
