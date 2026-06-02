# מערכת לניהול מרחוק של שרת

## Message Format
כל ההודעות יש להם תבנית קבועה
4 בתים  לכותרת (header)
4-byte unsigned int header, network byte order
הפרוטוקול מעביר טקסט ומידע בינארי מעביר בעזרת קידוד ל (latin-1 )


---

## Commands

### 1. `DIR`
**Client → Server**
```
DIR <path>
```
**Server → Client**
```
<file1>\n<file2>\n...
Empty directory
Error: <reason>
```

---

### 2. `DELETE`
**Client → Server**
```
DELETE <path>
```
**Server → Client**
```
Deleted successfully
Error: <reason>
```

---

### 3. `COPY`
**Client → Server**
```
COPY <src> <dst>
```
**Server → Client**
```
Copied successfully
Error: <reason>
```

---

### 4. `EXECUTE`
**Client → Server**
```
EXECUTE <path>
```
**Server → Client**
```
Executed successfully
Error: <reason>
```

---

### 5. `TAKE_SCREENSHOT`
**Client → Server**
```
TAKE_SCREENSHOT
```
**Server → Client**
```
Screenshot taken
```

---

### 6. `SEND_PHOTO`
**Client → Server**
```
SEND_PHOTO
```
**Server → Client**
```
<image data as latin-1 encoded string>
```
Client saves received data to `client.jpg` (re-encoded as latin-1 bytes).

---

### 7. `EXIT`
**Client → Server**
```
EXIT
```
**Server → Client**
```
bye
```
Connection is closed after this exchange.

---

## Flow Summary

```
client                              server
  |                                   |
  |-- DIR <path> -------------------> |
  |<-- file list / error ------------ |
  |                                   |
  |-- DELETE <path> ----------------> |
  |<-- Deleted successfully / error - |
  |                                   |
  |-- COPY <src> <dst> -------------> |
  |<-- Copied successfully / error -- |
  |                                   |
  |-- EXECUTE <path> ---------------> |
  |<-- Executed successfully / error- |
  |                                   |
  |-- TAKE_SCREENSHOT --------------> |
  |<-- Screenshot taken ------------- |
  |                                   |
  |-- SEND_PHOTO -------------------> |
  |<-- <image bytes as latin-1> ----- |
  |  [save to client.jpg]             |
  |                                   |
  |-- EXIT -------------------------> |
  |<-- bye -------------------------- |
  |         [connection closed]       |
```

---

## Valid Commands Table

| Command          | Parameters     | Response                          |
|------------------|----------------|-----------------------------------|
| DIR              | path           | file list / "Empty directory" / error |
| DELETE           | path           | "Deleted successfully" / error    |
| COPY             | src, dst       | "Copied successfully" / error     |
| EXECUTE          | path           | "Executed successfully" / error   |
| TAKE_SCREENSHOT  | none           | "Screenshot taken"                |
| SEND_PHOTO       | none           | image data (latin-1 string)       |
| EXIT             | none           | "bye"                             |
