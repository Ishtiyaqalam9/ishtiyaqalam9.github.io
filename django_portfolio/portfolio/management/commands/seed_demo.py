"""Populate the site with your existing portfolio content.

Usage: python manage.py seed_demo
Safe to re-run: existing rows are updated, not duplicated.
"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from portfolio.models import (
    Achievement,
    Profile,
    Project,
    Skill,
    SkillGroup,
    TimelineItem,
    WishItem,
)


class Command(BaseCommand):
    help = "Seed profile, projects, achievements, skills, roles and wishlist."

    def handle(self, *args, **options):
        profile, _ = Profile.objects.update_or_create(
            pk=1,
            defaults={
                "name": "Ishtiyaq Alam",
                "headline": "CSE Student · Competitive Programmer · Django Developer",
                "tagline": "I build practical web applications and solve problems with code.",
                "about": (
                    "I am a Computer Science and Engineering student currently in the learning phase, "
                    "building a strong foundation in programming, data structures, algorithms, and software development.\n"
                    "Along with programming, I have working knowledge of databases and enjoy building simple backend "
                    "systems. My goal is to keep learning and grow into a developer who builds practical, impactful applications."
                ),
                "hero_roles": (
                    "CSE Student\nCompetitive Programmer\nSoftware Developer\n"
                    "Problem Solver\nDjango Enthusiast"
                ),
                "email": "ishtiyaqalam9562@gmail.com",
                "phone": "+880 1302-749010",
                "location": "Cumilla Cantonment, Cumilla",
                "permanent_address": "Fulgazi Upazila, Feni District, Chittagong Division, Bangladesh",
                "github": "https://github.com/Ishtiyaqalam9",
                "linkedin": "https://www.linkedin.com/in/ishtiyaq-alam-63a994227/",
                "codeforces": "https://codeforces.com/profile/1119074",
                "leetcode": "https://leetcode.com/u/Ishtiyaq_Alam/",
                "problems_solved": 400,
                "technologies_count": 10,
                "competitions_count": 3,
            },
        )

        projects = [
            {
                "title": "Clinova",
                "category": "Web Application",
                "description": (
                    "Clinova is a Django-based Chronic Care Management System designed to digitize patient records, "
                    "appointments, prescriptions, and healthcare services. It includes Doctor and Receptionist roles, "
                    "secure patient verification, and AI-powered assistance using Gemini and local Ollama models."
                ),
                "technologies": "Django, Gemini, Ollama, AI",
                "live_url": "https://clinova-coral.vercel.app/",
            },
            {
                "title": "UniCore",
                "category": "Web Application",
                "description": (
                    "UniCore is a Django-based University Management System designed to demonstrate how multiple "
                    "databases can be integrated into a single web application. It uses MySQL, PostgreSQL, MongoDB, "
                    "and SQLite to manage different types of data, with role-based portals for students, teachers, "
                    "and administrators."
                ),
                "technologies": "Django, MySQL, PostgreSQL, MongoDB, SQLite",
                "live_url": "https://youtu.be/HtWH4Gy5gVw?si=rXa_HpNsO68ev8U8",
            },
            {
                "title": "Personal Portfolio",
                "category": "Full Stack Web Application",
                "description": (
                    "A modern, database-backed personal portfolio built with Django and Tailwind CSS. "
                    "Projects, achievements, certificates, skills, education, roles, and wishlist are all "
                    "managed from a custom admin panel. Visitors can submit feedback and reviews, which "
                    "appear publicly only after admin approval. Fully responsive with a dark theme, "
                    "deployed on Vercel with PostgreSQL."
                ),
                "technologies": "Django, Tailwind CSS, PostgreSQL, Vercel",
                "live_url": "https://ishtiyaq.vercel.app/",
            },
        ]
        for index, item in enumerate(projects):
            Project.objects.update_or_create(
                slug=slugify(item["title"]),
                defaults={**item, "sort_order": index},
            )

        achievements = [
            ("ICPC Dhaka Regionals", "ICPC", "competition", "Regional Contestant"),
            ("IUPC BAIUST", "BAIUST", "competition", "Intra University Programming Contest"),
            ("IUPC BUP", "BUP", "competition", "Inter University Programming Contest"),
            ("BAIUST_Alpha_Squad", "BAIUST", "award", "Team Leader & Member"),
        ]
        for index, (title, issuer, kind, description) in enumerate(achievements):
            Achievement.objects.update_or_create(
                title=title,
                defaults={
                    "issuer": issuer,
                    "kind": kind,
                    "description": description,
                    "sort_order": index,
                },
            )

        skill_data = {
            "Languages": ("fa-solid fa-code", ["Python", "C/C++", "Java", "JavaScript"]),
            "Frameworks": ("fa-solid fa-layer-group", ["Django", "React", "Next.js", "Tailwind CSS"]),
            "Databases": ("fa-solid fa-database", ["MySQL", "PostgreSQL", "MongoDB", "SQLite"]),
            "Tools & Others": ("fa-solid fa-tools", ["GitHub Actions", "Data Science", "HTML/CSS"]),
            "Concepts": ("fa-solid fa-brain", ["OOP", "DSA", "TOC", "DBMS", "Discrete Mathematics"]),
        }
        for group_index, (title, (icon, names)) in enumerate(skill_data.items()):
            group, _ = SkillGroup.objects.update_or_create(
                title=title, defaults={"icon": icon, "sort_order": group_index}
            )
            for skill_index, name in enumerate(names):
                Skill.objects.update_or_create(
                    group=group, name=name, defaults={"sort_order": skill_index}
                )

        roles = [
            ("Student - CSE", "BAIUST", "fa-solid fa-graduation-cap", "Education"),
            ("Assistant Secretary - BAIUST Computer Club", "Organizing tech events and workshops", "fa-solid fa-laptop-code", "Role"),
            ("Executive - BAIUST IEEE", "Contributing to IEEE student branch activities", "fa-solid fa-microchip", "Role"),
            ("Mentor - CP Master Program", "Guiding juniors in competitive programming", "fa-solid fa-chalkboard-teacher", "Role"),
            ("Tutor - Programming, Arabic & Others", "Teaching and mentoring fellow students", "fa-solid fa-book-reader", "Role"),
        ]
        for index, (title, subtitle, icon, date_label) in enumerate(roles):
            TimelineItem.objects.update_or_create(
                title=title,
                defaults={
                    "subtitle": subtitle,
                    "icon": icon,
                    "date_label": date_label,
                    "sort_order": index,
                },
            )

        wishes = [
            ("System Design Books", "📚"),
            ("Mechanical Keyboard", "⌨️"),
            ("Hajj", "🕋"),
            ("PhD", "🎓"),
            ("Travel with Teams", "✈️"),
            ("Buy a Car", "🚙"),
        ]
        for index, (title, emoji) in enumerate(wishes):
            WishItem.objects.update_or_create(
                title=title, defaults={"emoji": emoji, "sort_order": index}
            )

        self.stdout.write(self.style.SUCCESS("Portfolio seeded. Visit /admin/ to edit anything."))
        self.stdout.write(f"Profile: {profile.name}")
