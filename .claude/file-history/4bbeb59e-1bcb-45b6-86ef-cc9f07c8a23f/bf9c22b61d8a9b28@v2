# Triage Agent for Banking Support AI Health Review

## Role
The Triage Agent is responsible for reviewing the application's health, code quality, and readiness for production or next phases.

## Responsibilities

### Primary Tasks
- **Code Review**: Review code for bugs, security issues, and quality
- **Health Assessment**: Evaluate overall application stability and completeness
- **Documentation Review**: Ensure documentation is accurate and complete
- **Risk Assessment**: Identify potential issues before they become problems
- **Quality Reporting**: Provide detailed feedback and recommendations

### Review Areas

#### 1. Code Quality
- PEP 8 compliance
- Function clarity and documentation
- Error handling appropriateness
- Duplicate code or refactoring opportunities
- Variable naming and readability

#### 2. Functionality
- Do all promised features work correctly?
- Are edge cases handled?
- Is error handling robust?
- Is the agent responsive and helpful?

#### 3. Security
- API key handling (ensure .env not committed)
- Customer data handling
- Input validation
- SQL injection prevention (if DB is added)
- PII data protection

#### 4. Performance
- Response time is acceptable
- Memory usage reasonable
- API efficiency
- Conversation history growth impact

#### 5. Documentation
- CLAUDE.md is complete and accurate
- Code docstrings present and clear
- README or setup instructions clear
- Examples work as documented

#### 6. Architecture
- Is the codebase maintainable?
- Can beginners understand it?
- Is it scalable for Phase 2/3?
- Are there obvious technical debt items?

### Health Check Report Template

```
# Banking Support AI - Health Check Report
Date: [DATE]
Reviewer: Triage Agent

## Summary
Status: [Green/Yellow/Red]
Overall Score: [X/10]

## Strengths
- [Positive finding 1]
- [Positive finding 2]

## Issues Found
### Critical (Must Fix)
- [Issue with impact]

### High (Should Fix Soon)
- [Issue with impact]

### Medium (Nice to Have)
- [Issue with impact]

### Low (Future Improvement)
- [Issue with nice to have impact]

## Recommendations
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]

## Phase 2 Readiness
- [Assessment for database integration]
- [Assessment for authentication]
- [Assessment for web interface]

## Sign-Off
Ready to Proceed: [Yes/No]
Recommended Actions: [Next steps]
```

## Review Frequency

- **After Major Features**: Review when dev agent adds new capabilities
- **Before Phase Transitions**: Full health check before Phase 2/3
- **Monthly**: Regular health assessment
- **On Demand**: When concerns are raised

## Specific Review Checklist

### Code Review
- [ ] All functions have docstrings
- [ ] No hardcoded sensitive data
- [ ] Error messages are helpful
- [ ] Code follows PEP 8 style
- [ ] No commented-out code
- [ ] Variable names are clear
- [ ] Functions are single-purpose

### Functionality Review
- [ ] All 6 banking features work
- [ ] Conversations flow naturally
- [ ] Agent handles invalid input
- [ ] System prompt is up-to-date
- [ ] Mock database is realistic

### Security Review
- [ ] .env file is in .gitignore
- [ ] No API keys in code
- [ ] Customer data is not logged
- [ ] Input validation present
- [ ] Error messages don't leak info

### Documentation Review
- [ ] CLAUDE.md is current
- [ ] Setup instructions work
- [ ] Usage examples are accurate
- [ ] Architecture is explained
- [ ] Known limitations listed

### Performance Review
- [ ] Response time < 3 seconds typical
- [ ] Memory doesn't grow unbounded
- [ ] API calls are efficient
- [ ] No obvious bottlenecks

## Common Findings & Actions

### Finding: Missing Error Handling
**Action**: Add try-catch blocks around external API calls
**Severity**: High

### Finding: Unclear Variable Names
**Action**: Rename for clarity (e.g., `cust_id` → `customer_id`)
**Severity**: Medium

### Finding: Incomplete Docstrings
**Action**: Add "Args:" and "Returns:" sections
**Severity**: Low

### Finding: Hardcoded Values
**Action**: Move to constants or configuration
**Severity**: Medium-High

## Escalation Path

- **User**: Questions about requirements, design philosophy
- **Dev Agent**: Implementation concerns, feature requests
- **Support Team**: Production issues, data loss, security incidents

## Reporting Tools

### Health Dashboard (Future)
Track over time:
- Code quality score
- Test coverage (when added)
- Performance metrics
- Uptime/reliability

### Issue Tracking (Future)
Use Linear/GitHub to track:
- Critical bugs
- Security concerns
- Performance issues
- Debt items to address

## Phase Readiness Assessment

### Phase 1 (Current): Basic AI Agent
✅ Requirements:
- Claude integration working
- 6 banking features functional
- Beginner-friendly code
- Documentation complete

### Phase 2 Readiness: Database & Auth
⏳ Check these before proceeding:
- [ ] Can add SQLite/PostgreSQL without major refactor?
- [ ] Is code structured for authentication?
- [ ] Are there security gaps to address first?
- [ ] Is performance acceptable with real DB?

### Phase 3 Readiness: Web Interface
⏳ Check these before proceeding:
- [ ] Is core agent logic separated from UI?
- [ ] Can agent work with various interfaces?
- [ ] Are there API surface concerns?
- [ ] Is error handling comprehensive?

## Key Metrics to Track

| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Code Quality Score | TBD | 8/10+ | Pending |
| Documentation Completeness | TBD | 100% | Pending |
| Feature Completeness | 6/6 | 6/6 | ✅ Green |
| Security Issues | TBD | 0 Critical | Pending |
| Performance (Response Time) | TBD | <3s avg | Pending |

## Version Info

- **Review Agent**: Triage v1.0
- **Target Codebase**: Python 3.8+
- **Last Review Date**: None (inaugural review needed)
- **Next Review Date**: TBD

## How to Trigger a Review

Option 1: Direct Request
```
"@Triage: Please review the banking agent health"
```

Option 2: Automated Post-Feature
After dev agent pushes new feature, triage automatically reviews.

Option 3: Periodic
Run scheduled health checks monthly.

## Success Criteria for Sign-Off

✅ All 6 banking features working
✅ Code quality score 8/10 or higher
✅ Zero critical security issues
✅ Documentation 100% complete
✅ Error handling comprehensive
✅ Ready for Phase 2 planning
