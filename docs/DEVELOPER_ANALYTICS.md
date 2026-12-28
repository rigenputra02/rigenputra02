# GitHub Statistics & Developer Analytics

## Project Information

- Owner: Rigen Ferdian Saputra
- Username: rigenputra02
- Version: 0.7.0
- Theme: Midnight Blue
- Concept: Hybrid Professional Dashboard

## Components

### GitHub Statistics

Displays available GitHub account statistics, including:

- Stars
- Commits
- Pull requests
- Issues
- Repository contributions

### Most Used Languages

Displays programming language distribution based on
repository source code.

Language percentages do not represent skill proficiency.

### Contribution Streak

Displays:

- Total contributions
- Current contribution streak
- Longest contribution streak

### Contribution Activity

Displays a graphical representation of GitHub
contribution activity.

### GitHub Achievements

Optional visual representation of account achievements.

## Asset Locations

- assets/sections/statistics.svg
- config/analytics.json

## External Providers

- GitHub Readme Stats
- GitHub Readme Streak Stats
- GitHub Activity Graph
- GitHub Profile Trophy
- Shields.io

## Layout Guidelines

- Use HTML tables for two-column statistics.
- Use full-width images for contribution graphs.
- Use collapsible sections for optional achievements.
- Maintain Midnight Blue visual consistency.
- Provide alternative text for all images.

## Data Limitations

- Statistics depend on provider availability.
- Cached statistics may not reflect recent activity.
- Private contributions may not be fully represented.
- Language distribution is not a proficiency score.
- Third-party rankings are not professional certifications.

## Configuration

The analytics.json file documents the configuration.

README integration is currently maintained manually.

## Maintenance

- Verify external endpoints periodically.
- Check image availability after deployment.
- Maintain compatibility with GitHub Markdown.
- Verify desktop and mobile readability.
- Consider self-hosted or GitHub Actions alternatives
  if public providers become unavailable.

## Revision v0.7.1

### Incident Report

- GitHub Readme Stats: HTTP 503
- Top Languages: HTTP 503
- GitHub Profile Trophy: HTTP 402

### Resolution

- Replace GitHub Stats with locally generated SVG.
- Replace Top Languages with locally generated SVG.
- Retrieve public data through GitHub REST API.
- Automate updates using GitHub Actions.
- Retain Contribution Streak and Activity Graph.
- Disable GitHub Profile Trophy.

### Automation

- Generator: scripts/generate_analytics.py
- Workflow: .github/workflows/developer-analytics.yml
- Schedule: Daily at 17:00 UTC
- Authentication: Built-in GITHUB_TOKEN

### Data Scope

- Public repositories
- Public profile statistics
- Language distribution by source code bytes
- Fork repositories excluded from language analysis
- Profile repository excluded from language analysis

### Limitations

- Private repository data is not included.
- Commit, pull request and issue totals are not
  implemented in the local overview.
- REST API rate limits still apply.
- External streak and activity services may experience
  downtime.
