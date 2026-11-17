
# Apache Web Server Installation and Management

## Project Overview

This project demonstrates the installation, configuration, and management of an Apache HTTP web server on Ubuntu Linux.

As part of this project, I configured an Apache Virtual Host and deployed a personal portfolio website.

## Objectives

- Install and manage Apache HTTP Server.
- Understand Apache service management using systemctl.
- Configure a custom Virtual Host.
- Configure a website DocumentRoot.
- Deploy a custom HTML and CSS website.
- Verify website availability using curl.
- Examine Apache access and error logs.

## Technologies Used

- Ubuntu Linux
- Apache HTTP Server
- HTML5
- CSS3
- Bash
- curl
- systemctl

## Project Structure

```text
apache-web-server/
├── README.md
├── website/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── images/
├── screenshots/
└── docs/
```

## Apache Configuration

The website was configured using a custom Apache Virtual Host.

- ServerName: punith.local
- DocumentRoot: /var/www/punith-website
- Configuration file: /etc/apache2/sites-available/punith-website.conf

## Verification

The Apache configuration was tested using:

```bash
sudo apache2ctl configtest
```

The website response was checked using:

```bash
curl -I -H "Host: punith.local" http://localhost
```

The expected HTTP response was:

```text
HTTP/1.1 200 OK
```

## What I Learned

- Installing and managing Apache.
- Understanding Virtual Hosts.
- Configuring website directories.
- Deploying HTML and CSS files.
- Testing HTTP responses.
- Reading Apache access and error logs.
- Organising website source code for version control.

## Future Improvements

- Host the website publicly using AWS.
- Configure HTTPS.
- Connect a custom domain.
- Add more portfolio projects as I develop new skills.
## Screenshots

### Website Homepage
![Website Homepage](screenshots/homepage.png)

### Projects Section
![Projects Section](screenshots/projects.png)

## Apache Configuration

The Apache virtual host configuration used for this project is available here:

`config/punith-website.conf`

It defines:
- ServerName: punith.local
- DocumentRoot: /var/www/punith-website
- Directory access permissions
- Separate access and error logs

## Documentation

The complete command reference, including explanations and troubleshooting notes, is available here:

[Apache Web Server Command Reference](docs/apache-web-server-command-reference.pdf)
