-- Here’s a comprehensive practice set built around the classic Oracle `EMP` and `DEPT` tables. These questions are specifically designed to help you master:

* Self joins
* Employee-manager hierarchy problems
* Correlated subqueries
* EXISTS / NOT EXISTS
* Scalar subqueries
* Multi-level manager logic
* Department-wise comparisons
* Salary hierarchy questions

---

# Classic EMP and DEPT Structure

## EMP Table

| Column   | Meaning           |
| -------- | ----------------- |
| EMPNO    | Employee ID       |
| ENAME    | Employee Name     |
| JOB      | Job               |
| MGR      | Manager EMPNO     |
| HIREDATE | Joining Date      |
| SAL      | Salary            |
| COMM     | Commission        |
| DEPTNO   | Department Number |

## DEPT Table

| Column | Meaning         |
| ------ | --------------- |
| DEPTNO | Department ID   |
| DNAME  | Department Name |
| LOC    | Location        |

---

# SECTION 1 — Basic Self Join Questions

## 1. Display employee name along with manager name.

```sql
SELECT e.ename AS employee,
       m.ename AS manager
FROM emp e
LEFT JOIN emp m
ON e.mgr = m.empno;
```

---

## 2. Display employees who do not have managers.

```sql
SELECT ename
FROM emp
WHERE mgr IS NULL;
```

---

## 3. Display employee name, manager name, and manager salary.

```sql
SELECT e.ename,
       m.ename AS manager,
       m.sal AS manager_salary
FROM emp e
JOIN emp m
ON e.mgr = m.empno;
```

---

## 4. Find employees earning more than their managers.

```sql
SELECT e.ename,
       e.sal,
       m.ename AS manager,
       m.sal
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.sal > m.sal;
```

---

## 5. Find managers having at least one subordinate.

```sql
SELECT DISTINCT m.empno,
       m.ename
FROM emp e
JOIN emp m
ON e.mgr = m.empno;
```

---

## 6. Find employees working under KING.

```sql
SELECT e.ename
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE m.ename = 'KING';
```

---

## 7. Display all manager-subordinate pairs.

```sql
SELECT m.ename AS manager,
       e.ename AS employee
FROM emp e
JOIN emp m
ON e.mgr = m.empno;
```

---

# SECTION 2 — Intermediate Self Join Problems

## 8. Find employees hired before their managers.

```sql
SELECT e.ename,
       e.hiredate,
       m.ename,
       m.hiredate
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.hiredate < m.hiredate;
```

---

## 9. Find employees whose manager works in a different department.

```sql
SELECT e.ename,
       e.deptno,
       m.ename AS manager,
       m.deptno
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.deptno <> m.deptno;
```

---

## 10. Find employees having the same job as their manager.

```sql
SELECT e.ename,
       e.job,
       m.ename AS manager
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.job = m.job;
```

---

## 11. Find employees whose manager earns commission.

```sql
SELECT e.ename,
       m.ename AS manager
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE m.comm IS NOT NULL;
```

---

## 12. Find manager having maximum number of employees.

```sql
SELECT mgr,
       COUNT(*) AS employee_count
FROM emp
WHERE mgr IS NOT NULL
GROUP BY mgr
HAVING COUNT(*) = (
    SELECT MAX(cnt)
    FROM (
        SELECT COUNT(*) cnt
        FROM emp
        WHERE mgr IS NOT NULL
        GROUP BY mgr
    )
);
```

---

# SECTION 3 — Correlated Subquery Questions

## 13. Find employees earning more than average salary of their department.

```sql
SELECT e.ename,
       e.sal,
       e.deptno
FROM emp e
WHERE e.sal > (
    SELECT AVG(sal)
    FROM emp
    WHERE deptno = e.deptno
);
```

---

## 14. Find employees with highest salary in each department.

```sql
SELECT e.ename,
       e.sal,
       e.deptno
FROM emp e
WHERE e.sal = (
    SELECT MAX(sal)
    FROM emp
    WHERE deptno = e.deptno
);
```

---

## 15. Find employees hired first in each department.

```sql
SELECT e.*
FROM emp e
WHERE hiredate = (
    SELECT MIN(hiredate)
    FROM emp
    WHERE deptno = e.deptno
);
```

---

## 16. Find employees whose salary is above company average.

```sql
SELECT ename,
       sal
FROM emp
WHERE sal > (
    SELECT AVG(sal)
    FROM emp
);
```

---

## 17. Find departments having no employees.

```sql
SELECT d.deptno,
       d.dname
FROM dept d
WHERE NOT EXISTS (
    SELECT 1
    FROM emp e
    WHERE e.deptno = d.deptno
);
```

---

## 18. Find employees earning more than all employees in department 30.

```sql
SELECT ename,
       sal
FROM emp
WHERE sal > ALL (
    SELECT sal
    FROM emp
    WHERE deptno = 30
);
```

---

## 19. Find employees earning less than any employee in department 10.

```sql
SELECT ename,
       sal
FROM emp
WHERE sal < ANY (
    SELECT sal
    FROM emp
    WHERE deptno = 10
);
```

---

## 20. Find employees whose salary equals department average.

```sql
SELECT e.*
FROM emp e
WHERE sal = (
    SELECT AVG(sal)
    FROM emp
    WHERE deptno = e.deptno
);
```

---

# SECTION 4 — EXISTS / NOT EXISTS Mastery

## 21. Find departments having employees.

```sql
SELECT d.*
FROM dept d
WHERE EXISTS (
    SELECT 1
    FROM emp e
    WHERE e.deptno = d.deptno
);
```

---

## 22. Find employees who are managers.

```sql
SELECT *
FROM emp e
WHERE EXISTS (
    SELECT 1
    FROM emp x
    WHERE x.mgr = e.empno
);
```

---

## 23. Find employees who are not managers.

```sql
SELECT *
FROM emp e
WHERE NOT EXISTS (
    SELECT 1
    FROM emp x
    WHERE x.mgr = e.empno
);
```

---

## 24. Find managers managing employees from multiple departments.

```sql
SELECT m.empno,
       m.ename
FROM emp m
WHERE EXISTS (
    SELECT 1
    FROM emp e
    WHERE e.mgr = m.empno
    GROUP BY e.mgr
    HAVING COUNT(DISTINCT e.deptno) > 1
);
```

---

# SECTION 5 — Tough Manager Hierarchy Questions

## 25. Find grand-manager of each employee.

```sql
SELECT e.ename AS employee,
       m.ename AS manager,
       gm.ename AS grand_manager
FROM emp e
LEFT JOIN emp m
ON e.mgr = m.empno
LEFT JOIN emp gm
ON m.mgr = gm.empno;
```

---

## 26. Find employees who report indirectly to KING.

```sql
SELECT e.ename
FROM emp e
JOIN emp m
ON e.mgr = m.empno
JOIN emp gm
ON m.mgr = gm.empno
WHERE gm.ename = 'KING';
```

---

## 27. Find employees whose manager’s manager is in same department.

```sql
SELECT e.ename
FROM emp e
JOIN emp m
ON e.mgr = m.empno
JOIN emp gm
ON m.mgr = gm.empno
WHERE e.deptno = gm.deptno;
```

---

## 28. Find top-level managers.

```sql
SELECT *
FROM emp
WHERE empno IN (
    SELECT DISTINCT mgr
    FROM emp
    WHERE mgr IS NOT NULL
)
AND mgr IS NULL;
```

---

## 29. Find leaf employees (employees without subordinates).

```sql
SELECT *
FROM emp e
WHERE NOT EXISTS (
    SELECT 1
    FROM emp x
    WHERE x.mgr = e.empno
);
```

---

## 30. Find chain length under each manager.

(Hierarchical query — Oracle specific)

```sql
SELECT LEVEL,
       ename,
       mgr
FROM emp
START WITH mgr IS NULL
CONNECT BY PRIOR empno = mgr;
```

---

# SECTION 6 — Advanced Correlated Subquery Challenges

## 31. Find second highest salary in each department.

```sql
SELECT e.deptno,
       e.ename,
       e.sal
FROM emp e
WHERE 1 = (
    SELECT COUNT(DISTINCT sal)
    FROM emp
    WHERE deptno = e.deptno
    AND sal > e.sal
);
```

---

## 32. Find employees earning more than department minimum but less than department maximum.

```sql
SELECT e.*
FROM emp e
WHERE sal > (
    SELECT MIN(sal)
    FROM emp
    WHERE deptno = e.deptno
)
AND sal < (
    SELECT MAX(sal)
    FROM emp
    WHERE deptno = e.deptno
);
```

---

## 33. Find departments where every employee earns above 1000.

```sql
SELECT d.deptno
FROM dept d
WHERE NOT EXISTS (
    SELECT 1
    FROM emp e
    WHERE e.deptno = d.deptno
    AND e.sal <= 1000
);
```

---

## 34. Find employees sharing same salary in same department.

```sql
SELECT e.*
FROM emp e
WHERE EXISTS (
    SELECT 1
    FROM emp x
    WHERE x.deptno = e.deptno
    AND x.sal = e.sal
    AND x.empno <> e.empno
);
```

---

## 35. Find managers earning less than average salary of subordinates.

```sql
SELECT m.ename,
       m.sal
FROM emp m
WHERE m.sal < (
    SELECT AVG(e.sal)
    FROM emp e
    WHERE e.mgr = m.empno
);
```

---

# SECTION 7 — Ultra Important Interview Questions

## 36. Difference between SELF JOIN and CORRELATED SUBQUERY?

### Self Join

* Joins table with itself
* Good for hierarchy relationships
* Usually faster

### Correlated Subquery

* Inner query depends on outer query row
* Executes repeatedly
* Useful for row-wise comparisons

---

## 37. Which is faster: JOIN or Correlated Subquery?

Usually:

* JOIN is faster
* Correlated subqueries may execute repeatedly

But Oracle optimizer may rewrite internally.

---

## 38. Difference between EXISTS and IN?

### EXISTS

* Stops after first match
* Better for large datasets

### IN

* Compares full result set
* Better for small datasets

---

# SECTION 8 — Real Test-Level Practice Problems (Without Solutions)

Try these yourself first.

1. Find employees earning more than their grand-manager.
2. Find managers with exactly 2 subordinates.
3. Find departments where manager salary average exceeds employee salary average.
4. Find employee hierarchy till 3 levels.
5. Find employees who joined before all their subordinates.
6. Find employees whose manager is also a clerk.
7. Find managers managing employees with different jobs.
8. Find employees earning same as their manager.
9. Find employees whose manager has no manager.
10. Find departments where all employees have commission.
11. Find manager with highest-paid subordinate.
12. Find employees not sharing department with manager.
13. Find employees earning top 3 salaries department-wise.
14. Find employees who are both manager and subordinate.
15. Find managers whose every subordinate earns > 1000.

---

# Most Important Concepts To Master

Focus heavily on:

* Table aliasing (`e`, `m`, `x`)
* `EXISTS` vs `NOT EXISTS`
* `ANY`, `ALL`
* Correlated subquery execution
* Self join logic
* Oracle hierarchical queries
* Aggregate subqueries
* Department-wise calculations

---

# Golden Rule for Self Join

```sql
FROM emp e
JOIN emp m
ON e.mgr = m.empno
```

Think:

* `e` → employee
* `m` → manager

This single pattern solves 70% of hierarchy questions.
