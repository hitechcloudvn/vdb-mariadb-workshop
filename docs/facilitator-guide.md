> **English** | [Tiếng Việt](facilitator-guide.vi.md)

# Facilitator guide

## Before the day

* Send [prerequisites](prerequisites.md) one week ahead; ask participants to run the smoke test.
* Build the slides: `npx @marp-team/marp-cli slides/en/workshop.md -o workshop-en.html`
  (or download the HTML/PDF attached to the GitHub release).
* Run every lab yourself with `scripts/run-lab.sh 01` … `06` — the script seeds, proves the
  checker fails, applies the reference solution and proves the checker passes.
* Prepare a spare machine or a shared vDB MariaDB instance (one database per participant) for
  people whose laptops cannot run Docker.

## During the labs

* Pairs work well: one drives the agent, one reviews what it proposes.
* Insist on the pattern **agent proposes → human reviews → checker verifies**. The point is not
  that the agent can write SQL, but that the team keeps control.
* `check.sh` failures are learning moments: read the assertion message together.
* Reset a lab at any time by running its seed again.

## Common problems

| Symptom | Fix |
|---|---|
| `set LAB_ROOT_PASSWORD` | `set -a; . ./.env; set +a` in the current shell |
| Port 3306 busy | stop the local MariaDB/MySQL or change the port mapping and `LAB_PORT` |
| Lab 4: unknown type `VECTOR` | you are on the 11.4 server; use the `vector` service (port 3308) |
| Lab 5: `Slave_IO_Running: Connecting` | wrong `repl` password or the replica was started without `--profile lab5` network |
| Lab 6: binlog commands fail | use the `db` service from `compose.yaml` (binary logging enabled) |

## Messaging guidelines

* This workshop is an independent HiTechCloud project; do not present it as endorsed by, or
  official material of, the MariaDB Foundation or MariaDB plc.
* When talking about vDB MariaDB, stick to the public product page
  (<https://hitechcloud.vn/en/vdb-mariadb/>) — no price or SLA promises in the session.

## Licence

Slides and texts: CC BY 4.0 — reuse them, keep the attribution "HiTechCloud". Code (checkers,
scripts, SQL): Apache-2.0.
