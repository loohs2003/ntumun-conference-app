# NTUMUN Conference Webapp
#### Description: A webapp for my school's Model United Nations. It aims to give delegations and those attending a convenient location to look for info of the event, and for secreteriat members to update the page easily so as to keep information timely for attendees.

These are the key features:
- Accounts are pre created and delegates are able to log in with a unique username and password, an SQL table stores their info (password hashed)
- Each account is assigned a role and a council, with one account being the admin account which is allowed to access the /admin route that renders a page with buttons to add or delete from the agenda and annoucements pages. Admins are also able to customise their announcements to target them to only certain roles or councils
- For other than the admin, users are able to view the agenda and annoucements page, the page is places latest annoucements from the top and splits the agenda by days for easy viewing, the pages refreshes the table every 5 seconds , allowing delegates to view latest updates without refreshing the page
- Security features: Users able to view only annoucements directed at them, they will be redirected to homepage if they type /admin in their link. There is also a function that checks if the person is the admin account which enables this

Database file and certain files not included for privacy reasons

