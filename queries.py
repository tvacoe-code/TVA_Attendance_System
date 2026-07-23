from datetime import date

today = date.today()
today_str = today.strftime("%Y-%m-%d")
table_name = f"DeviceLogs_{today.month}_{today.year}"


def admin_query():

    return f"""
SELECT
ROW_NUMBER() OVER (ORDER BY MIN(A.LogDate)) AS [வ.எண்],

T.EmployeeName + ' | ' + ISNULL(T.ContactNo,'') AS [பெயர்],

STUFF(
(
SELECT ', ' + CONVERT(VARCHAR(5),A2.LogDate,108)
FROM {table_name} A2
WHERE
A2.UserId=T.EmployeeCode
AND CAST(A2.LogDate AS DATE)='{today_str}'
ORDER BY A2.LogDate
FOR XML PATH(''),TYPE
).value('.','NVARCHAR(MAX)')
,1,2,'') AS [நேரம்]

FROM Employees T
INNER JOIN {table_name} A
ON A.UserId=T.EmployeeCode

WHERE

T.Status='Working'
AND T.EmployeeName IS NOT NULL
AND CAST(A.LogDate AS DATE)='{today_str}'

GROUP BY

T.EmployeeCode,
T.EmployeeName,
T.ContactNo

ORDER BY MIN(A.LogDate)
"""


def employee_query():

    return f"""
SELECT

T.EmployeeName + ' | ' + ISNULL(T.ContactNo,'') AS [பெயர்],

STUFF(

(

SELECT ', ' + CONVERT(VARCHAR(5),A2.LogDate,108)

FROM {table_name} A2

WHERE

A2.UserId=T.EmployeeCode

AND CAST(A2.LogDate AS DATE)='{today_str}'

ORDER BY A2.LogDate

FOR XML PATH(''),TYPE

).value('.','NVARCHAR(MAX)')

,1,2,'')

AS [நேரம்]

FROM Employees T

WHERE

T.EmployeeName=?

AND T.Status='Working'
"""