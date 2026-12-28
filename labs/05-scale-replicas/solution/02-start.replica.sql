-- Reference solution for lab 5, on the replica: replicate from the primary using GTID.
-- The primary has binary logging since start-up, so the replica can replay from the beginning.
STOP SLAVE;
CHANGE MASTER TO
  MASTER_HOST = 'primary',
  MASTER_PORT = 3306,
  MASTER_USER = 'repl',
  MASTER_PASSWORD = '${LAB_REPL_PASSWORD}',
  MASTER_USE_GTID = slave_pos,
  MASTER_CONNECT_RETRY = 5;
START SLAVE;
