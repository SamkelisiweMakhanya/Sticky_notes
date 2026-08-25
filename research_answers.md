**RESEARCH ANSWERS**



1. **Preserving application state across HTTP requests**



HTTP is fundamentally stateless: each request from a browser is independent, so the server does not automatically remember what happened in an earlier request. Web applications preserve state by combining client-side identifiers, normally cookies, with server-side state such as sessions. A session gives a user a unique session identifier, which the browser sends back with subsequent requests. The server can then use that identifier to retrieve the associated session data. Django's default session engine stores session data in the database, while the browser normally holds the session key in a cookie. Django's `Session Middleware` makes the session available through `request.session`, and `Authentication Middleware` uses the session to attach the current user to `request.user`. When a user logs in, Django's authentication system saves the user's ID and authentication backend in the session, allowing later requests to recognise the user. Logging out clears the current session data. Security settings are important: Django's default session cookie is `Http Only`, and `Same Site` defaults to `Lax`, helping reduce some client-side script and cross-site request risks. In practice, state management therefore combines cookies, sessions, middleware, and authentication rather than changing HTTP itself. 



**2. Django migrations with MariaDB**



Django migrations provide a controlled way to translate model changes into database schema changes. The usual process begins by configuring the `DATABASES` setting in `settings.py` for the MariaDB database and supplying the database name, user, password, host and port. A database driver is also required; Django's documentation identifies `my sql client` as a DB API driver for MySQL/MariaDB. After the model definitions are ready, `python manage.py make migrations` examines model changes and creates migration files. These files should be kept with the project because they describe the schema changes and their dependencies. The next step is `python manage.py migrate`, which applies the pending migrations to the configured database and creates or alters the required tables. Developers can use `python manage.py showmigrations` to inspect which migrations have been applied. For a server-based database, the database should be backed up and migrations should be tested before applying them to production. Migration behaviour also depends on the database engine; Django notes that MySQL-family databases do not provide transactional schema alteration in the same way as databases such as PostgreSQL, so failed schema operations may require manual recovery. Django 6.1 supports MariaDB 10.11 and higher. 





