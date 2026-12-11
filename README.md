# NTUMUN Conference Web App

A full-stack web application built for Nanyang Technological University's Model United Nations (NTUMUN). It gives delegates and attendees a centralized hub for live event information while enabling Secretariat members to push timely updates with minimal friction.

## Key Features

* **Secure Account Management:** Pre-created delegate accounts stored in an SQL database with hashed passwords. Each account is assigned a specific role and council, alongside a dedicated admin account.
* **Admin Dashboard (`/admin`):** Enables the admin to add or delete agenda items and announcements. Announcements can be customized and targeted to specific roles or councils.
* **Real-Time Delegate View:** Displays announcements from newest to oldest and organizes the conference agenda by day for easy navigation. The interface refreshes table data every 5 seconds, ensuring delegates receive live updates without manually reloading the page.
* **Role-Based Access Control:** Server-side checks verify admin privileges before granting access to `/admin`, automatically redirecting unauthorized users back to the homepage. Delegates only see announcements relevant to their assigned role or council.

> **Note:** The database and selected configuration files are excluded from this repository for privacy and security reasons.
