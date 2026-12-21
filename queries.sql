-- CS-117 Open-Ended Lab: Campus Computer Lab Help Desk (Task 2)
-- Database: helpdesk.db | Table: devices

-- Query 1: Which devices currently need repair, and where/who are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Query 2: How many devices does the lab have of each device type?
SELECT device_type, COUNT(*) AS device_count
FROM devices
GROUP BY device_type
ORDER BY device_count DESC, device_type;

-- Query 3: How many devices are in each status (Active, Repair, Spare)?
SELECT status, COUNT(*) AS status_count
FROM devices
GROUP BY status
ORDER BY status;
