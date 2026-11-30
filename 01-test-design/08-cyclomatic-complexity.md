# Cyclomatic Complexity & Basis Path Testing (Độ phức tạp Chu trình McCabe)

> **Nguồn tham khảo:** Thomas J. McCabe (1976), ISTQB CTAL / White-Box Testing, `Static_Testing.pdf`. [A Complexity Measure](https://wwwbroy.in.tum.de/lehre/vorlesungen/vse/WS2004/1976_mccabet_complexity_measure.pdf)

**Cyclomatic Complexity** (ký hiệu $V(G)$), do Thomas J. McCabe đề xuất, đo lường **độ phức tạp cấu trúc luồng điều khiển** của một hàm hoặc module dựa trên đồ thị luồng điều khiển (*Control Flow Graph — CFG*). Trong **Basis Path Testing**, $V(G)$ là số đường đi độc lập tuyến tính trong một bộ cơ sở của CFG. Số test case tối thiểu để đạt **100% Branch Coverage** có thể thấp hơn, vì một lần chạy có thể phủ nhánh của nhiều điểm quyết định.

---

## 1. Ba công thức tính Cyclomatic Complexity $V(G)$

Khi đã vẽ Control Flow Graph $G$ của một hàm (liên thông, 1 điểm vào – 1 điểm ra):

### Công thức 1 (Tổng quát theo đồ thị):
$$V(G) = E - N + 2$$
- $E$ (*Edges*): Tổng số cạnh có hướng.
- $N$ (*Nodes*): Tổng số đỉnh (khối lệnh / nút điều kiện).

**Vì sao có $+2$?** Tạm bỏ hướng mũi tên để đếm số chu trình độc lập về mặt cấu trúc. Một **cây khung** nối đủ $N$ nút mà chưa tạo vòng, nên dùng đúng $N-1$ cạnh. Trong cây đã có đúng một đường nối hai đầu của mỗi cạnh còn lại. Thêm cạnh đó vào cây sẽ khép một vòng mới. Các vòng này độc lập vì mỗi vòng chứa một cạnh riêng nằm ngoài cây. Vậy CFG gốc có $E-(N-1)=E-N+1$ chu trình độc lập về mặt cấu trúc.

McCabe thêm **một cạnh giả từ Exit về Entry** để khép mỗi đường chạy hoàn chỉnh thành một hành trình khép kín. Khi mọi nút đều đi được từ Entry và đi tiếp được tới Exit, đồ thị sau khi thêm cạnh này liên thông mạnh. Định lý McCabe sử dụng cho biết số chu trình độc lập có hướng khi đó bằng số chu trình độc lập về mặt cấu trúc. Số nút vẫn là $N$ và số cạnh thành $E+1$, nên

$$V(G) = (E+1) - (N-1) = E-N+2.$$

Thử với hàm chạy thẳng Entry → Lệnh → Exit. Có $E=2$ và $N=3$, nên $V(G)=1$, ứng với một đường chạy hoàn chỉnh. Cạnh Exit → Entry chỉ dùng trong phép suy ra. Khi áp dụng $E-N+2$, hãy đếm $E$ trên CFG gốc.

### Công thức 2 (Nhanh nhất khi đọc code — theo số điểm quyết định):
$$V(G) = P + 1$$
- $P$ (*Predicate nodes*): Tổng số **điểm quyết định nhị phân** (*decision points*) trong hàm.

**Vì sao có $+1$?** Đếm mỗi cạnh theo nút mà nó đi ra. Trừ Exit, mọi nút có ít nhất một cạnh đi ra, cho ta $N-1$ cạnh. Mỗi nút quyết định nhị phân có thêm đúng một cạnh thứ hai, cho ta thêm $P$ cạnh. Khi mọi điểm quyết định đều có hai cạnh đi ra, ta có

$$E = (N-1)+P \quad\Longrightarrow\quad V(G) = E-N+2 = P+1.$$

Nếu một nút có $k$ cạnh đi ra, nó đóng góp $k-1$ thay vì $1$. Cách đếm tổng quát là bắt đầu từ $1$ rồi cộng phần cạnh đi ra vượt quá một ở từng nút, bỏ qua Exit.

- **Quy tắc đếm $P$ trong Java / Python / C#:**
  - Mỗi `if`, `else if` → `+1` *(lưu ý: `else` đơn thuần KHÔNG cộng, vì nó chỉ là nhánh False của `if`!)*.
  - Mỗi vòng lặp `for`, `while`, `do-while` → `+1`.
  - Với `switch` hoặc `try/catch`, đếm theo các cạnh đi ra mà CFG thực sự biểu diễn. Ví dụ, một nút `switch` có hai cạnh đi tới `case` và một cạnh đi tới `default` đóng góp $3-1=2$.
  - Mỗi toán tử ba ngôi `?:` → `+1`.
  - **Lưu ý quan trọng về `&&` / `||` (Short-circuit predicates):** Nếu tính ở mức **điều kiện nguyên tử / nhánh bytecode** (như SonarQube, JaCoCo, McCabe mở rộng): `if (A && B)` có **2** điều kiện rẽ nhánh (`A` và `B`) nên cộng `+2` (tức mỗi `&&` hoặc `||` cộng thêm `+1`). Khi thi ISTQB, cần xem đề bài quy ước đếm `if` đơn là `+1` hay đếm từng toán tử logic `&&`/`||` là `+1`!

### Công thức 3 (Trực quan trên đồ thị phẳng):
$$V(G) = R$$
- $R$: Tổng số **vùng kín (*bounded regions*)** cộng thêm **1 vùng ngoài cùng** (*unbounded region*) bao quanh đồ thị phẳng.

**Vì sao lấy cả vùng bên ngoài?** Bắt đầu từ cây khung với $N-1$ cạnh. Cây chưa bao kín vùng nào nên chỉ có một vùng bên ngoài. Mỗi cạnh còn lại, khi được thêm vào theo bản vẽ phẳng, chia một vùng thành hai. Có $E-(N-1)$ cạnh như vậy, nên

$$R = 1 + [E-(N-1)] = E-N+2 = V(G).$$

Đây cũng là công thức Euler $N-E+R=2$ cho đồ thị phẳng liên thông. Hãy đếm vùng trên **CFG gốc**, vẽ sao cho các cạnh chỉ gặp nhau tại nút chung. Khi lần theo đường biên của mỗi vùng, có thể bỏ qua hướng mũi tên.

---

## 2. Ý nghĩa & Ngưỡng đánh giá rủi ro (McCabe Risk Thresholds)

| Giá trị $V(G)$ | Mức độ phức tạp | Đánh giá rủi ro & Khả năng kiểm thử |
| :---: | :--- | :--- |
| **1 – 10** | Đơn giản, cấu trúc tốt | Rủi ro thấp, dễ đọc, dễ viết Unit Test và bảo trì. |
| **11 – 20** | Trung bình – Hơi phức tạp | Rủi ro trung bình, cần test kỹ hơn và cân nhắc tách hàm. |
| **21 – 50** | Phức tạp cao | Rủi ro cao, rất dễ sót bug ở các nhánh ẩn, khó đạt coverage cao. |
| **> 50** | Quá phức tạp (Untestable) | Rủi ro cực cao — hầu như không thể test triệt để; **bắt buộc phải refactor!** |

> **Liên hệ Static Analysis:** Công cụ như **Ruff** (quy tắc `C901` — McCabe complexity), **SonarQube**, **Checkstyle** đều tính $V(G)$ tự động và cảnh báo khi một hàm vượt quá `10` (hoặc `15`).

---

## 3. Ví dụ từng bước: Vẽ CFG, tính $V(G)$ và tìm Basis Paths

Xét hàm Java kiểm tra điều kiện áp dụng giảm giá trên **TechStore**:

```java
public double applyDiscount(double amount, boolean isVip, boolean hasCoupon) {
    double finalPrice = amount;        // Node 1: Entry & khởi tạo
    if (amount <= 0) {                 // Node 2: Quyết định 1
        return 0;                      // Node 3
    }
    if (isVip) {                       // Node 4: Quyết định 2
        finalPrice = finalPrice * 0.9; // Node 5
    }
    if (hasCoupon) {                   // Node 6: Quyết định 3
        finalPrice = finalPrice - 20;  // Node 7
    }
    return Math.max(0, finalPrice);    // Node 8: Exit
}
```
*(Để dễ vẽ đồ thị chuẩn 1 Exit, giả sử Node 3 và Node 8 nối về cùng một nút kết thúc `End` — Node 9).*

### Bước 1: Vẽ Control Flow Graph (CFG)

```mermaid
flowchart TD
    N1["1. Start & finalPrice = amount"]
    N2{"2. amount <= 0 ?"}
    N3["3. return 0"]
    N4{"4. isVip ?"}
    N5["5. finalPrice *= 0.9"]
    N6{"6. hasCoupon ?"}
    N7["7. finalPrice -= 20"]
    N8["8. finalPrice = max(0, finalPrice)"]
    N9(["9. End / Return"])

    N1 --> N2
    N2 -->|"True"| N3 --> N9
    N2 -->|"False"| N4
    N4 -->|"True"| N5 --> N6
    N4 -->|"False"| N6
    N6 -->|"True"| N7 --> N8
    N6 -->|"False"| N8
    N8 --> N9
```

### Bước 2: Tính $V(G)$ bằng cả 3 công thức để kiểm chéo
1. **Theo $E - N + 2$:**
   - Đếm Nodes: $N = 9$ (`N1` đến `N9`).
   - Đếm Edges: `1→2`, `2→3`, `3→9`, `2→4`, `4→5`, `5→6`, `4→6`, `6→7`, `7→8`, `6→8`, `8→9` → $E = 11$.
   - $V(G) = 11 - 9 + 2 = \mathbf{4}$.
2. **Theo $P + 1$:**
   - Có 3 điểm quyết định (`N2`, `N4`, `N6`) → $P = 3$.
   - $V(G) = 3 + 1 = \mathbf{4}$.
3. **Theo số vùng $R$:**
   - Lần theo đường biên và bỏ qua hướng mũi tên, ta thấy 3 vùng kín (`4–5–6–4`, `6–7–8–6`, `2–3–9–8–6–4–2`) và 1 vùng bên ngoài, tổng cộng **4 vùng**.

→ Cả 3 cách đều cho **$V(G) = 4$**, nên một bộ đường đi cơ sở có 4 đường. Riêng để phủ 100% nhánh trong ví dụ này cần ít nhất **3 test case**. Một test chạy `amount <= 0` và thoát sớm. Hai test còn lại chạy `amount > 0`, một test bật cả `isVip` và `hasCoupon`, test kia tắt cả hai. Như vậy mỗi nút `if` đều đã chạy cả True và False.

### Bước 3: Liệt kê 4 Basis Paths & Thiết kế Test Cases tương ứng

| Path ID | Đường đi trên CFG | Điều kiện kích hoạt | Bộ Input mẫu | Expected Output |
| :---: | :--- | :--- | :--- | :---: |
| **Path 1** | `1 → 2 → 3 → 9` | `amount <= 0` | `amount = 0, isVip = false, hasCoupon = false` | `0` |
| **Path 2** | `1 → 2 → 4 → 6 → 8 → 9` | `amount > 0`, `!isVip`, `!hasCoupon` | `amount = 100, isVip = false, hasCoupon = false` | `100` |
| **Path 3** | `1 → 2 → 4 → 5 → 6 → 8 → 9` | `amount > 0`, `isVip`, `!hasCoupon` | `amount = 100, isVip = true, hasCoupon = false` | `90` |
| **Path 4** | `1 → 2 → 4 → 6 → 7 → 8 → 9` | `amount > 0`, `!isVip`, `hasCoupon` | `amount = 100, isVip = false, hasCoupon = true` | `80` |

> **Lưu ý quan trọng:** 4 Basis Paths trên đảm bảo **100% Branch Coverage** (mỗi nhánh ở `N2, N4, N6` đều đã chạy cả True và False) và **100% Statement Coverage**, nhưng chưa phủ hết mọi *combination path* (ví dụ đường đi kết hợp cả `isVip = true` VÀ `hasCoupon = true` — đường này cũng rất quan trọng về nghiệp vụ để kiểm tra thứ tự trừ `10%` trước hay trừ `20` trước!). Đó là lý do ở thực tế ta luôn kết hợp **White-box Basis Paths + Black-box Decision Table**.

---

## 4. Làm gì khi một hàm có Cyclomatic Complexity quá cao? (Góc nhìn Dev + SDET)

1. **Áp dụng Early Return (Guard Clauses):** Trả về lỗi ngay đầu hàm thay vì lồng `if-else` sâu 4–5 tầng (giảm độ sâu lồng ghép giúp dễ đọc dù $V(G)$ giữ nguyên hoặc giảm).
2. **Tách hàm theo trách nhiệm đơn (Extract Method):** Tách `validateOrder()`, `calculateVipDiscount()`, `applyCoupon()` thành các hàm nhỏ có $V(G) \le 5$ → mỗi hàm viết Unit Test cực nhanh và rõ ràng.
3. **Thay `if-else if` dài bằng Strategy Pattern / Map lookup:** Khi có 10 loại voucher hay 10 trạng thái, dùng `Map<VoucherType, DiscountStrategy>` giúp giảm mạnh $V(G)$ trong hàm điều phối chính.
