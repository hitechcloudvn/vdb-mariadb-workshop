-- Reference solution for lab 1.
CREATE USER 'mcp_reader'@'%' IDENTIFIED BY '${LAB_MCP_PASSWORD}'
  WITH MAX_USER_CONNECTIONS 5 MAX_STATEMENT_TIME 10;
GRANT SELECT, SHOW VIEW ON startup.* TO 'mcp_reader'@'%';
