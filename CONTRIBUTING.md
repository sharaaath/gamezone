# Contributing to GameZone

## How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes following the code style
4. Run tests to ensure nothing breaks
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Development Workflow

This project uses an agent-based workflow:

1. **Manager** - Analyzes requirements and assigns tasks
2. **Developer** - Implements features
3. **Reviewer** - Reviews code for bugs and quality
4. **Tester** - Creates and runs tests
5. **Package** - Builds the .deb package

See `agents/` folder for detailed agent specifications.

## Test Coverage

Please ensure all new features include:
- Unit tests where applicable
- Integration tests for game logic
- UI tests for new screens/buttons

Run tests:
```bash
cd testing
python3 run_tests.py
```

## Coding Standards

- Use ES6+ JavaScript features
- Follow consistent naming conventions
- Add comments for complex logic
- Keep functions focused and single-purpose

## Issue Tracking

Use GitHub issues to report bugs or request features.

## Thank You

Thank you for contributing to GameZone!