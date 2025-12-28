## Prompt Chaining

```mermaid
flowchart TD
    A[Input] --> B[Prompt Step 1]
    B --> C[Prompt Step 2]
    C --> D[Prompt Step N]
    D --> E[Output]

    style B fill:#eef
    style C fill:#eef
    style D fill:#eef


---

###  Planning Pattern

 `docs/diagrams/core/planning.md`

```markdown
## Planning → Worker Selection

```mermaid
flowchart TD
    G[Goal / Intent]
    G --> P[Planning Pattern]
    P --> W[Worker List]

    style P fill:#ffe


---

###  Parallelization

📄 `docs/diagrams/execution/parallelization.md`

```markdown
## Parallel Execution Pattern

```mermaid
flowchart TD
    S[Supervisor]
    S --> P[Parallel Pattern]

    P --> W1[Task 1]
    P --> W2[Task 2]
    P --> W3[Task 3]

    W1 --> R
    W2 --> R
    W3 --> R

    R[Aggregated Results]

    style P fill:#def


---

###  Planning → Parallel Supervisor

 `docs/diagrams/multi_agent/planning_parallel_supervisor.md`

```markdown
## Planning → Parallel Supervisor

```mermaid
flowchart TD
    G[Goal]
    G --> P[Planning]
    P --> S[Supervisor]

    S --> PP[Parallel Pattern]
    PP --> W1[Worker A]
    PP --> W2[Worker B]
    PP --> W3[Worker C]

    W1 --> S
    W2 --> S
    W3 --> S

    style P fill:#ffe
    style S fill:#fdf
***

---

## 6️⃣ Governance Pattern Diagrams

### 🛡️ Supervisor Reflection

📄 `docs/diagrams/governance/supervisor_reflection.md`

```markdown
## Supervisor Reflection

```mermaid
flowchart TD
    R[Worker Results]
    R --> SR[Supervisor Reflection]

    SR --> A[Accept]
    SR --> RT[Retry]
    SR --> H[Escalate]

    style SR fill:#fcc
***

---

### 🧑 Human-in-the-Loop

📄 `docs/diagrams/governance/hitl.md`

```markdown
## Human-in-the-Loop

```mermaid
flowchart TD
    D[Supervisor Decision]
    D -->|Escalate| H[Human Review]
    H --> O[Approved / Rejected]

    style H fill:#ffd

***


