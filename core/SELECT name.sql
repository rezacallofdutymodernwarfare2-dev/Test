SELECT name
FROM sqlite_master
WHERE type = 'table';

PRAGMA table_info(users);


SELECT * FROM users;