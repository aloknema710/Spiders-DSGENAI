use oracle_practice;
-- 1. Display all employees with their department names.
SELECT e.ename, d.dname
FROM emp e
JOIN dept d
ON e.deptno = d.deptno;


-- 2. List employees who earn more than the average salary of their department.
SELECT ename, sal, deptno
FROM emp e
WHERE sal > (
    SELECT AVG(sal)
    FROM emp
    WHERE deptno = e.deptno
);


-- 3. Show employee name, salary, and department name sorted by department and salary descending.
SELECT e.ename, e.sal, d.dname
FROM emp e
JOIN dept d
ON e.deptno = d.deptno
ORDER BY d.dname, e.sal DESC;


-- 4. Find the number of employees in each department.
SELECT deptno, COUNT(*) AS total_employees
FROM emp
GROUP BY deptno;


-- 5. Display departments having more than 3 employees.
SELECT deptno, COUNT(*) AS total_employees
FROM emp
GROUP BY deptno
HAVING COUNT(*) > 3;


-- 6. Find employees hired before their manager.
SELECT e.ename AS employee, m.ename AS manager, e.hiredate, m.hiredate
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.hiredate < m.hiredate;


-- 7. Show employees whose salary is higher than their manager's salary.
SELECT e.ename AS employee, e.sal AS emp_salary,
       m.ename AS manager, m.sal AS mgr_salary
FROM emp e
JOIN emp m
ON e.mgr = m.empno
WHERE e.sal > m.sal;


-- 8. List employees who work in the same department as KING.
SELECT ename
FROM emp
WHERE deptno = (
    SELECT deptno
    FROM emp
    WHERE ename = 'KING'
);


-- 9. Display the highest salary in each department.
SELECT deptno, MAX(sal) AS highest_salary
FROM emp
GROUP BY deptno;


-- 10. Show department names with total salary paid in that department.
SELECT d.dname, SUM(e.sal) AS total_salary
FROM emp e
JOIN dept d
ON e.deptno = d.deptno
GROUP BY d.dname;


-- 11. List employees whose commission is NULL.
SELECT ename
FROM emp
WHERE comm IS NULL;


-- 12. Find employees who do not belong to any department.
SELECT ename
FROM emp
WHERE deptno IS NULL;


-- 13. Display employees hired in the same year as SCOTT.
SELECT ename, hiredate
FROM emp
WHERE EXTRACT(YEAR FROM hiredate) = (
    SELECT EXTRACT(YEAR FROM hiredate)
    FROM emp
    WHERE ename = 'SCOTT'
);


-- 14. Find employees with salary between the minimum and maximum salary of department 30.
SELECT ename, sal
FROM emp
WHERE sal BETWEEN
      (SELECT MIN(sal) FROM emp WHERE deptno = 30)
  AND (SELECT MAX(sal) FROM emp WHERE deptno = 30);


-- 15. List employee names with their manager names.
SELECT e.ename AS employee,
       m.ename AS manager
FROM emp e
LEFT JOIN emp m
ON e.mgr = m.empno;


-- 16. Find employees earning more than the average salary of all employees.
SELECT ename, sal
FROM emp
WHERE sal > (
    SELECT AVG(sal)
    FROM emp
);


-- 17. List employees whose salary is the highest in their department.
SELECT ename, deptno, sal
FROM emp e
WHERE sal = (
    SELECT MAX(sal)
    FROM emp
    WHERE deptno = e.deptno
);


-- 18. Find employees who earn the same salary as someone in department 30.
SELECT ename, sal
FROM emp
WHERE sal IN (
    SELECT sal
    FROM emp
    WHERE deptno = 30
)
AND deptno <> 30;


-- 19. Display departments that have no employees.
SELECT d.deptno, d.dname
FROM dept d
LEFT JOIN emp e
ON d.deptno = e.deptno
WHERE e.empno IS NULL;


-- 20. Find employees who have the same job as SMITH.
SELECT ename, job
FROM emp
WHERE job = (
    SELECT job
    FROM emp
    WHERE ename = 'SMITH'
)
AND ename <> 'SMITH';


-- 21. Display employees hired before the average hire date of their department.
SELECT ename, hiredate, deptno
FROM emp e
WHERE hiredate < (
    SELECT AVG(hiredate)
    FROM emp
    WHERE deptno = e.deptno
);


-- 22. List employees who work in the department with the highest total salary.
SELECT ename, deptno, sal
FROM emp
WHERE deptno = (
    SELECT deptno
    FROM (
        SELECT deptno,
               SUM(sal) AS total_sal
        FROM emp
        GROUP BY deptno
        ORDER BY total_sal DESC
    )
    WHERE ROWNUM = 1
);


-- 23. Show employees who earn the minimum salary in their department.
SELECT ename, deptno, sal
FROM emp e
WHERE sal = (
    SELECT MIN(sal)
    FROM emp
    WHERE deptno = e.deptno
);


-- 24. Find departments where average salary is greater than 2000.
SELECT deptno,
       AVG(sal) AS avg_salary
FROM emp
GROUP BY deptno
HAVING AVG(sal) > 2000;


-- 25. List employees whose salary is greater than all employees in department 30.
SELECT ename, sal
FROM emp
WHERE sal > ALL (
    SELECT sal
    FROM emp
    WHERE deptno = 30
);


-- 26. Rank employees by salary within each department.
SELECT deptno,
       ename,
       sal,
       RANK() OVER (PARTITION BY deptno ORDER BY sal DESC) AS salary_rank
FROM emp;


-- 27. Display top 3 highest-paid employees in each department.
SELECT *
FROM (
    SELECT deptno,
           ename,
           sal,
           DENSE_RANK() OVER (PARTITION BY deptno ORDER BY sal DESC) AS rnk
    FROM emp
)
WHERE rnk <= 3;


-- 28. Find employees whose salary is greater than the previous employee in hire date order.
SELECT ename,
       hiredate,
       sal,
       LAG(sal) OVER (ORDER BY hiredate) AS previous_salary
FROM emp
QUALIFY sal > LAG(sal) OVER (ORDER BY hiredate);

-- Alternative for Oracle versions without QUALIFY
SELECT *
FROM (
    SELECT ename,
           hiredate,
           sal,
           LAG(sal) OVER (ORDER BY hiredate) AS previous_salary
    FROM emp
)
WHERE sal > previous_salary;


-- 29. Calculate cumulative salary for employees ordered by hire date.
SELECT ename,
       hiredate,
       sal,
       SUM(sal) OVER (
           ORDER BY hiredate
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS cumulative_salary
FROM emp;


-- 30. Show the difference between employee salary and department average salary.
SELECT ename,
       deptno,
       sal,
       ROUND(
           sal - AVG(sal) OVER (PARTITION BY deptno),
           2
       ) AS difference_from_avg
FROM emp;


-- 31. Display each employee with percentage of total department salary.
SELECT ename,
       deptno,
       sal,
       ROUND(
           (sal / SUM(sal) OVER (PARTITION BY deptno)) * 100,
           2
       ) AS dept_salary_percentage
FROM emp;


-- 32. Show running count of employees by hire date.
SELECT ename,
       hiredate,
       COUNT(*) OVER (
           ORDER BY hiredate
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_employee_count
FROM emp;


-- 33. Find second highest salary in each department.
SELECT deptno,
       ename,
       sal
FROM (
    SELECT deptno,
           ename,
           sal,
           DENSE_RANK() OVER (
               PARTITION BY deptno
               ORDER BY sal DESC
           ) AS rnk
    FROM emp
)
WHERE rnk = 2;


-- 34. Show employees whose salary is greater than the department median salary.
SELECT ename,
       deptno,
       sal
FROM (
    SELECT ename,
           deptno,
           sal,
           MEDIAN(sal) OVER (PARTITION BY deptno) AS dept_median
    FROM emp
)
WHERE sal > dept_median;


-- 35. Identify employees who are in the top 20% salary of their department.
SELECT deptno,
       ename,
       sal,
       percentile_rank
FROM (
    SELECT deptno,
           ename,
           sal,
           PERCENT_RANK() OVER (
               PARTITION BY deptno
               ORDER BY sal
           ) AS percentile_rank
    FROM emp
)
WHERE percentile_rank >= 0.8;



-- =====================================================
-- EMPLOYEE HIERARCHY & ADVANCED SALARY QUERIES
-- =====================================================

-- =====================================================
-- 36. Display employee hierarchy starting from KING
-- =====================================================

SELECT LEVEL,
       EMPNO,
       ENAME,
       JOB,
       MGR
FROM EMP
START WITH ENAME = 'KING'
CONNECT BY PRIOR EMPNO = MGR;


-- =====================================================
-- 37. Show level of each employee in the management hierarchy
-- =====================================================

SELECT LEVEL AS HIERARCHY_LEVEL,
       EMPNO,
       ENAME,
       MGR
FROM EMP
START WITH MGR IS NULL
CONNECT BY PRIOR EMPNO = MGR;


-- =====================================================
-- 38. Find employees who do not manage anyone
-- =====================================================

SELECT *
FROM EMP E
WHERE EMPNO NOT IN (
    SELECT DISTINCT MGR
    FROM EMP
    WHERE MGR IS NOT NULL
);


-- =====================================================
-- 39. List managers with number of subordinates
-- =====================================================

SELECT M.EMPNO,
       M.ENAME,
       COUNT(E.EMPNO) AS SUBORDINATE_COUNT
FROM EMP M
JOIN EMP E
ON M.EMPNO = E.MGR
GROUP BY M.EMPNO, M.ENAME;


-- =====================================================
-- 40. Find employees who are indirectly managed by KING
-- =====================================================

SELECT EMPNO,
       ENAME,
       LEVEL
FROM EMP
WHERE LEVEL > 1
START WITH ENAME = 'KING'
CONNECT BY PRIOR EMPNO = MGR;


-- =====================================================
-- 41. Find employees whose salary is higher than the
--     average salary of employees hired after them
-- =====================================================

SELECT E1.EMPNO,
       E1.ENAME,
       E1.SAL
FROM EMP E1
WHERE E1.SAL >
(
    SELECT AVG(E2.SAL)
    FROM EMP E2
    WHERE E2.HIREDATE > E1.HIREDATE
);


-- =====================================================
-- 42. List departments where every employee earns more than 2000
-- =====================================================

SELECT DEPTNO
FROM EMP
GROUP BY DEPTNO
HAVING MIN(SAL) > 2000;


-- =====================================================
-- 43. Find employees whose salary is above the average
--     of their manager's department
-- =====================================================

SELECT E.EMPNO,
       E.ENAME,
       E.SAL
FROM EMP E
JOIN EMP M
ON E.MGR = M.EMPNO
WHERE E.SAL >
(
    SELECT AVG(SAL)
    FROM EMP
    WHERE DEPTNO = M.DEPTNO
);


-- =====================================================
-- 44. Identify salary gaps between consecutive employees
--     within each department
-- =====================================================

SELECT E1.DEPTNO,
       E1.ENAME,
       E1.SAL,
       (
           SELECT MIN(E2.SAL)
           FROM EMP E2
           WHERE E2.DEPTNO = E1.DEPTNO
             AND E2.SAL > E1.SAL
       ) - E1.SAL AS SALARY_GAP
FROM EMP E1
ORDER BY E1.DEPTNO, E1.SAL;


-- =====================================================
-- 45. Find departments with increasing salary trend
--     based on hire date
-- =====================================================

SELECT DISTINCT E1.DEPTNO
FROM EMP E1
WHERE NOT EXISTS
(
    SELECT 1
    FROM EMP E2
    JOIN EMP E3
      ON E2.DEPTNO = E3.DEPTNO
     AND E2.HIREDATE < E3.HIREDATE
    WHERE E2.DEPTNO = E1.DEPTNO
      AND E2.SAL > E3.SAL
);


-- =====================================================
-- 46. Determine employees who have been promoted
--     (salary greater than any previous employee hired
--      before them in same department)
-- =====================================================

SELECT E1.EMPNO,
       E1.ENAME,
       E1.DEPTNO,
       E1.SAL
FROM EMP E1
WHERE E1.SAL >
(
    SELECT MAX(E2.SAL)
    FROM EMP E2
    WHERE E2.DEPTNO = E1.DEPTNO
      AND E2.HIREDATE < E1.HIREDATE
);


-- =====================================================
-- 47. Show employees whose salary is the closest
--     to their department average
-- =====================================================

SELECT E.DEPTNO,
       E.EMPNO,
       E.ENAME,
       E.SAL
FROM EMP E
WHERE ABS(E.SAL -
(
    SELECT AVG(SAL)
    FROM EMP
    WHERE DEPTNO = E.DEPTNO
))
=
(
    SELECT MIN(
        ABS(E2.SAL -
        (
            SELECT AVG(SAL)
            FROM EMP
            WHERE DEPTNO = E2.DEPTNO
        ))
    )
    FROM EMP E2
    WHERE E2.DEPTNO = E.DEPTNO
);


-- =====================================================
-- 48. Identify departments where the highest-paid employee
--     earns more than double the department average
-- =====================================================

SELECT DEPTNO
FROM EMP
GROUP BY DEPTNO
HAVING MAX(SAL) > 2 * AVG(SAL);


-- =====================================================
-- 49. Find employees who earn more than all employees
--     hired after them
-- =====================================================

SELECT E1.EMPNO,
       E1.ENAME,
       E1.SAL
FROM EMP E1
WHERE E1.SAL >
ALL
(
    SELECT E2.SAL
    FROM EMP E2
    WHERE E2.HIREDATE > E1.HIREDATE
);


-- =====================================================
-- 50. Department-wise Top 2 Salaries
--     Without Using Analytic Functions
-- =====================================================

SELECT E1.DEPTNO,
       E1.ENAME,
       E1.SAL
FROM EMP E1
WHERE 2 >
(
    SELECT COUNT(DISTINCT E2.SAL)
    FROM EMP E2
    WHERE E2.DEPTNO = E1.DEPTNO
      AND E2.SAL > E1.SAL
)
ORDER BY E1.DEPTNO, E1.SAL DESC;
