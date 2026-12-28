-- Reference solution for lab 5, on the primary: a replication account.
CREATE USER 'repl'@'%' IDENTIFIED BY '${LAB_REPL_PASSWORD}';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'%';
