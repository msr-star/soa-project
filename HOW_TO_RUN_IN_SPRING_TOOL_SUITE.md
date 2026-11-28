# How to Import & Run CraveDash in Spring Tool Suite (STS) / Eclipse

## 🚀 1-Minute Import Guide

### Step 1: Import into STS / Eclipse
1. Launch **Spring Tool Suite (STS)** or **Eclipse**.
2. Click **File** $\rightarrow$ **Import...** in the top menu.
3. In the import wizard, expand **Maven** and select **Existing Maven Projects** $\rightarrow$ Click **Next**.
4. In **Root Directory**, click **Browse...** and select this unzipped folder (`cravedash-engine`).
5. STS will automatically detect the parent project and all 6 microservices:
   - `cravedash-parent`
   - `eureka-server`
   - `api-gateway`
   - `auth-service`
   - `restaurant-service`
   - `order-service`
   - `payment-service`
6. Click **Finish**. STS will index all projects cleanly without any compilation or missing folder errors.

---

### Step 2: How to Run Eureka Server in Spring Boot
1. In the **Package Explorer** or **Project Explorer** in STS:
2. Expand **`eureka-server`** $\rightarrow$ **`src/main/java`** $\rightarrow$ **`com.cravedash.eureka`**.
3. Right-click **`EurekaServerApplication.java`**.
4. Click **Run As** $\rightarrow$ **Spring Boot App** *(or Run As $\rightarrow$ Java Application)*.
5. In the STS Console window, you will see the Spring Boot banner:
   ```
     .   ____          _            __ _ _
    /\\ / ___'_ __ _ _(_)_ __  __ _ \ \ \ \
   ( ( )\___ | '_ | '_| | '_ \/ _` | \ \ \ \
    \\/  ___)| |_)| | | | | || (_| |  ) ) ) )
     '  |____| .__|_| |_|_| |_\__, | / / / /
    =========|_|==============|___/=/_/_/_/
    :: Spring Boot ::                (v3.2.5)
   ```
6. Open your web browser and go to:
   👉 **http://localhost:8761**
   You will see the **Netflix Eureka Service Discovery Dashboard** live!

---

### Step 3: Running Other Microservices in Sequence
Run each application similarly by right-clicking its main application class $\rightarrow$ **Run As** $\rightarrow$ **Spring Boot App**:
1. **`auth-service`** $\rightarrow$ `com.cravedash.auth.AuthServiceApplication` (Port 8081)
2. **`restaurant-service`** $\rightarrow$ `com.cravedash.restaurant.RestaurantServiceApplication` (Port 8082)
3. **`payment-service`** $\rightarrow$ `com.cravedash.payment.PaymentServiceApplication` (Port 8084)
4. **`order-service`** $\rightarrow$ `com.cravedash.order.OrderServiceApplication` (Port 8083)
5. **`api-gateway`** $\rightarrow$ `com.cravedash.gateway.ApiGatewayApplication` (Port 8080)

When refreshed, **http://localhost:8761** will show all services registered in the Eureka table!

---

### ⚡ Super Fast Alternative: 1-Click Batch Launchers
If you don't want to start all 6 services manually one-by-one:
- **`run-jars.bat`**: Double-click this file to launch all 6 pre-compiled Spring Boot JARs in separate terminal windows and open Eureka + Web UI automatically in 5 seconds!
- **`run-all.bat`**: Runs Maven directly and starts all microservices.
