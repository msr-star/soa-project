import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    COLOR_BG_DARK = RGBColor(15, 23, 42)       # Slate 900 #0F172A
    COLOR_CARD_DARK = RGBColor(30, 41, 59)     # Slate 800 #1E293B
    COLOR_BG_LIGHT = RGBColor(248, 250, 252)   # Slate 50  #F8FAFC
    COLOR_CARD_LIGHT = RGBColor(255, 255, 255) # Pure White #FFFFFF
    COLOR_BORDER_LIGHT = RGBColor(226, 232, 240) # Slate 200 #E2E8F0
    COLOR_BORDER_DARK = RGBColor(51, 65, 85)   # Slate 700 #334155

    COLOR_PRIMARY_NAVY = RGBColor(15, 23, 42)  # #0F172A
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_CYAN = RGBColor(6, 182, 212)         # #06B6D4
    COLOR_EMERALD = RGBColor(16, 185, 129)     # #10B981
    COLOR_ORANGE = RGBColor(249, 115, 22)      # #F97316
    COLOR_INDIGO = RGBColor(99, 102, 241)      # #6366F1
    COLOR_ROSE = RGBColor(244, 63, 94)         # #F43F5E
    COLOR_TEXT_MAIN = RGBColor(30, 41, 59)     # #1E293B
    COLOR_TEXT_MUTED = RGBColor(100, 116, 139) # #64748B
    COLOR_TEXT_LIGHT_MUTED = RGBColor(148, 163, 184) # #94A3B8

    def add_blank_slide(is_dark=False):
        slide = prs.slides.add_slide(blank_layout)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = COLOR_BG_DARK if is_dark else COLOR_BG_LIGHT
        bg.line.fill.background() # No border
        return slide

    def add_header(slide, category, title, is_dark=False):
        # Category Badge
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(0.35))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.name = 'Calibri'
        p_cat.font.size = Pt(10.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = COLOR_CYAN if is_dark else COLOR_INDIGO

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.65))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.name = 'Calibri'
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_WHITE if is_dark else COLOR_PRIMARY_NAVY

        # Accent Line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_BORDER_DARK if is_dark else COLOR_BORDER_LIGHT
        line.line.fill.background()

    def add_card(slide, left, top, width, height, title, items, is_dark=False, accent_color=None, subtitle=None):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_DARK if is_dark else COLOR_CARD_LIGHT
        card.line.color.rgb = COLOR_BORDER_DARK if is_dark else COLOR_BORDER_LIGHT
        card.line.width = Pt(1)

        # Top Accent Strip if specified
        if accent_color:
            strip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.08))
            strip.fill.solid()
            strip.fill.fore_color.rgb = accent_color
            strip.line.fill.background()

        tb = slide.shapes.add_textbox(left + Inches(0.28), top + Inches(0.22), width - Inches(0.56), height - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        # Card Title
        p_title = tf.paragraphs[0]
        p_title.text = title
        p_title.font.name = 'Calibri'
        p_title.font.size = Pt(15)
        p_title.font.bold = True
        p_title.font.color.rgb = accent_color if accent_color else (COLOR_WHITE if is_dark else COLOR_PRIMARY_NAVY)

        if subtitle:
            p_sub = tf.add_paragraph()
            p_sub.text = subtitle
            p_sub.font.name = 'Calibri'
            p_sub.font.size = Pt(10)
            p_sub.font.italic = True
            p_sub.font.color.rgb = COLOR_TEXT_LIGHT_MUTED if is_dark else COLOR_TEXT_MUTED
            p_sub.space_after = Pt(8)
        else:
            p_title.space_after = Pt(8)

        # Card Items
        for item in items:
            p = tf.add_paragraph()
            p.space_after = Pt(6)
            p.font.name = 'Calibri'
            p.font.size = Pt(11)
            
            if isinstance(item, tuple):
                bold_part, reg_part = item
                run1 = p.add_run()
                run1.text = "• " + bold_part + ": "
                run1.font.bold = True
                run1.font.color.rgb = COLOR_CYAN if is_dark else COLOR_PRIMARY_NAVY
                
                run2 = p.add_run()
                run2.text = reg_part
                run2.font.bold = False
                run2.font.color.rgb = COLOR_WHITE if is_dark else COLOR_TEXT_MAIN
            else:
                p.text = "• " + str(item)
                p.font.color.rgb = COLOR_WHITE if is_dark else COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Dark Navy Theme)
    # =========================================================================
    s1 = add_blank_slide(is_dark=True)
    
    # Category tag
    tag_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(0.4))
    tf1 = tag_box.text_frame
    p1 = tf1.paragraphs[0]
    p1.text = "ACADEMIC REVIEW 2 • SOA & DISTRIBUTED SYSTEMS • PROJECT DEFENSE"
    p1.font.name = 'Calibri'
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_CYAN

    # Main Project Title
    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.3), Inches(1.2))
    tf_t = t_box.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = "CraveDash Mobility Services"
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(36)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE

    # Subtitle
    sub_box = s1.shapes.add_textbox(Inches(1.0), Inches(3.2), Inches(11.3), Inches(0.8))
    tf_s = sub_box.text_frame
    p_s = tf_s.paragraphs[0]
    p_s.text = "A Fault-Tolerant, Hyperlocal On-Demand Food Logistics Platform Powered by Spring Boot Microservices, Netflix Eureka Service Discovery & Distributed API Gateway"
    p_s.font.name = 'Calibri'
    p_s.font.size = Pt(14)
    p_s.font.color.rgb = COLOR_TEXT_LIGHT_MUTED

    # Metadata Badges Box
    meta_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.3), Inches(11.3), Inches(1.8))
    meta_box.fill.solid()
    meta_box.fill.fore_color.rgb = COLOR_CARD_DARK
    meta_box.line.color.rgb = COLOR_BORDER_DARK
    
    tf_m = meta_box.text_frame
    tf_m.margin_left = Inches(0.3)
    tf_m.margin_top = Inches(0.25)
    
    pm1 = tf_m.paragraphs[0]
    pm1.text = "Project Code: PS034 / 24SDCS03R   |   Review Phase: Academic Review 2 Evaluation"
    pm1.font.bold = True
    pm1.font.size = Pt(12)
    pm1.font.color.rgb = COLOR_EMERALD
    pm1.space_after = Pt(8)

    pm2 = tf_m.add_paragraph()
    pm2.text = "Key Focus Areas: Microservice Architecture, JWT Cryptographic Authentication, CRUD Catalog with Client Load Balancing, and Service Mesh Verification"
    pm2.font.size = Pt(11)
    pm2.font.color.rgb = COLOR_WHITE
    pm2.space_after = Pt(6)

    pm3 = tf_m.add_paragraph()
    pm3.text = "Target Platform: Java 25 / Spring Boot 3.2.5 • Spring Cloud 2023 • PostgreSQL / H2 • Modern Responsive Client"
    pm3.font.size = Pt(10)
    pm3.font.color.rgb = COLOR_TEXT_LIGHT_MUTED

    # =========================================================================
    # SLIDE 2: PROJECT INTRODUCTION & DOMAIN OVERVIEW
    # =========================================================================
    s2 = add_blank_slide(is_dark=False)
    add_header(s2, "Background & Motivation", "1. Introduction & Domain Overview", is_dark=False)
    
    add_card(s2, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Hyperlocal On-Demand Logistics",
             [
                 ("Domain Surge", "Rapid evolution of quick-commerce and instant food delivery platforms demanding sub-second latency and 99.99% system availability."),
                 ("Spike Profiles", "Hyperlocal traffic exhibits extreme peak unpredictability during lunch (12-2 PM) and dinner (7-10 PM) rush hours."),
                 ("Multi-Party Synergy", "Requires synchronized, low-latency interaction between Consumers, Kitchen Partners, and Operations Delivery Fleet."),
                 ("Zero-Downtime Demand", "A 10-second failure during peak dinner rush leads to thousands in lost revenue, cart abandonment, and customer dissatisfaction.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s2, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "The CraveDash Vision & Objectives",
             [
                 ("Decoupled Design", "Replaces monolithic single-point-of-failure architectures with autonomous, independently scalable Spring Boot microservices."),
                 ("Stateless Security", "Employs cryptographic HMAC-SHA256 JSON Web Tokens (JWT) ensuring zero-session memory bloat on gateway servers."),
                 ("Dynamic Elasticity", "Integrates Netflix Eureka Service Registry for automated heartbeat monitoring, client-side discovery, and zero-downtime routing."),
                 ("Role-Specific Portals", "Provides isolated role portals for Customers (browsing & checkout), Partners (kitchen CRUD), and Admins (mesh auditing).")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 3: TERMINOLOGY & METHODOLOGY
    # =========================================================================
    s3 = add_blank_slide(is_dark=False)
    add_header(s3, "Theoretical Foundations", "2. Core Terminology & Engineering Methodology", is_dark=False)

    w_card4 = Inches(2.75)
    h_card4 = Inches(5.0)
    top_pos = Inches(1.8)

    add_card(s3, Inches(0.8), top_pos, w_card4, h_card4,
             "Service-Oriented (SOA)",
             [
                 ("Definition", "Software architectural model where discrete business functions are modularized into independent services communicating via network protocols."),
                 ("Boundary Context", "Each service acts as a distinct domain entity owning its business logic and data schema."),
                 ("Interoperability", "Services exchange standardized JSON payloads over HTTP REST endpoints.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s3, Inches(3.75), top_pos, w_card4, h_card4,
             "Service Discovery",
             [
                 ("Registry Concept", "Netflix Eureka server maintains dynamic records of active service instance hostnames, ports, and health statuses."),
                 ("Heartbeat Ping", "Instances broadcast heartbeats every 30 seconds; unresponsive nodes are auto-evicted."),
                 ("No Hardcoding", "Completely eliminates hardcoded IP addresses or brittle static config files.")
             ],
             accent_color=COLOR_CYAN)

    add_card(s3, Inches(6.7), top_pos, w_card4, h_card4,
             "API Gateway Pattern",
             [
                 ("Reverse Proxy", "Acts as the unified front door (Port 8000) for all external client queries."),
                 ("Cross-Cutting", "Consolidates CORS policies, SSL termination, and request routing in one perimeter layer."),
                 ("Decoupled Routing", "Clients talk only to Gateway; internal service topologies remain protected.")
             ],
             accent_color=COLOR_EMERALD)

    add_card(s3, Inches(9.65), top_pos, w_card4, h_card4,
             "Stateless JWT Auth",
             [
                 ("3-Part Token", "Composed of Header.Payload.Signature encoded via standard Base64URL format."),
                 ("HMAC-SHA256", "Cryptographic signature guarantees authenticity and payload immutability."),
                 ("Stateless Flow", "Gateway verifies tokens in microseconds without querying a centralized session DB.")
             ],
             accent_color=COLOR_ORANGE)

    # =========================================================================
    # SLIDE 4: THE PROBLEM STATEMENT
    # =========================================================================
    s4 = add_blank_slide(is_dark=False)
    add_header(s4, "Problem Formulation", "3. The Problem: Monolithic Architecture Breakdown", is_dark=False)

    add_card(s4, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "The Single Point of Failure (SPOF)",
             [
                 ("Architectural Tightly-Coupled Monolith", "Traditional food delivery applications package Authentication, Catalog, Orders, and Payments into a single codebase and JAR/WAR artifact."),
                 ("Cascading Catastrophes", "A memory leak, unhandled exception, or thread pool exhaustion in Payment Processing pulls down the entire application—preventing users even from browsing menus."),
                 ("Shared Database Bottleneck", "All modules query a shared database instance; a heavy analytics or reporting query locks tables, freezing transactional checkouts."),
                 ("Deployment Rigidity", "Fixing a minor typo in a restaurant dish requires rebuilding and redeploying the massive entire monolithic application.")
             ],
             accent_color=COLOR_ROSE)

    add_card(s4, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Scalability & Operational Inefficiencies",
             [
                 ("Disproportionate Scaling", "During peak meal times, catalog browsing volume is 20x higher than payment processing. In a monolith, scaling browsing requires duplicating the entire heavy application stack."),
                 ("Massive Cloud Waste", "High memory and CPU footprint as idle modules scale unnecessarily alongside bottlenecked components."),
                 ("Team Friction & Slow Releases", "Multiple engineering squads modify the same codebase, creating high merge conflicts, regression testing delays, and sluggish release cycles."),
                 ("Hardcoded Port Nightmares", "Static endpoint configurations break instantly when services are containerized or dynamically relocated across cloud subnets.")
             ],
             accent_color=COLOR_ORANGE)

    # =========================================================================
    # SLIDE 5: WORKFLOW PROBLEM & BOTTLENECK ANALYSIS
    # =========================================================================
    s5 = add_blank_slide(is_dark=False)
    add_header(s5, "Workflow Friction", "4. Workflow Breakdown in Traditional Platforms", is_dark=False)

    w3 = Inches(3.7)
    h3 = Inches(5.0)

    add_card(s5, Inches(0.8), Inches(1.8), w3, h3,
             "Checkout Locking Stalls",
             [
                 ("Synchronous Chaining", "Traditional workflows process checkout through tightly coupled sequential database calls."),
                 ("Thread Starvation", "If a third-party payment gateway takes 4 seconds, Tomcat threads block. 200 concurrent checkouts exhaust the pool."),
                 ("Systemic Hang", "Incoming users browsing dishes encounter 504 Gateway Timeouts because all server worker threads are blocked.")
             ],
             accent_color=COLOR_ROSE,
             subtitle="Order & Payment Concurrency Failure")

    add_card(s5, Inches(4.8), Inches(1.8), w3, h3,
             "Network Topology Brittleness",
             [
                 ("Hardcoded IP Addresses", "Monoliths rely on hardcoded configuration files (e.g., `localhost:8081`, `192.168.1.10`)."),
                 ("Dynamic Cloud Churn", "In modern cloud or container environments, instance IP addresses change upon restart or auto-scale."),
                 ("Silent Dropouts", "Traffic routes to dead nodes, triggering connection refused errors and broken user sessions.")
             ],
             accent_color=COLOR_ORANGE,
             subtitle="Discovery & Routing Rigidity")

    add_card(s5, Inches(8.8), Inches(1.8), w3, h3,
             "Heavy Centralized Sessions",
             [
                 ("Stateful Memory Bloat", "Traditional servers store HTTP sessions in server RAM or shared Redis memory."),
                 ("Scaling Limits", "Every active user session consumes memory. Flash sales with 50,000 users lead to Out-Of-Memory (OOM) crashes."),
                 ("Sticky Session Failures", "If server node #2 crashes, all logged-in sessions hosted on that node are abruptly logged out.")
             ],
             accent_color=COLOR_INDIGO,
             subtitle="Authentication Scalability Limits")

    # =========================================================================
    # SLIDE 6: EXISTING SYSTEM AND DRAWBACKS
    # =========================================================================
    s6 = add_blank_slide(is_dark=False)
    add_header(s6, "Comparative Analysis", "5. Existing System vs. Architectural Drawbacks", is_dark=False)

    add_card(s6, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0),
             "Comprehensive Architectural Drawback Matrix",
             [
                 ("Tight Coupling & High Blast Radius", "Existing monolithic food ordering platforms bind all business entities into a single deployable unit. A failure in one minor feature destroys system-wide availability."),
                 ("Single Point of Database Contention", "Shared SQL database schemas create severe row-locking and table-locking contention during high-volume flash sales and promotion events."),
                 ("Rigid & Costly Horizontal Scaling", "Inability to scale individual high-traffic bottlenecks (e.g., Restaurant Menu Browsing) independently of compute-heavy modules (e.g., Payment Reconciliation)."),
                 ("No Fault Tolerance or Circuit Breaking", "Lack of autonomous service discovery or client-side load balancing means transient network spikes trigger unhandled cascade crashes."),
                 ("Sluggish Continuous Integration / CD", "Massive single code repositories impede rapid agile delivery; regression risks necessitate comprehensive manual testing for minor hotfixes."),
                 ("Stateful Session Dependency", "Reliance on server-side HTTP session storage creates memory leaks and blocks true stateless microservice scalability.")
             ],
             accent_color=COLOR_ROSE)

    # =========================================================================
    # SLIDE 7: OUR PROPOSED SYSTEM
    # =========================================================================
    s7 = add_blank_slide(is_dark=False)
    add_header(s7, "Solution Architecture", "6. Proposed CraveDash SOA Microservices System", is_dark=False)

    add_card(s7, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "The 6 Autonomous Microservices",
             [
                 ("Eureka Service Registry (:8761)", "Dynamic discovery hub where all microservices publish availability and heartbeat health pings."),
                 ("Spring Cloud API Gateway (:8000)", "Single perimeter edge router resolving service paths dynamically via `lb://` protocol and Eureka lookup."),
                 ("Auth Service (:8081)", "Issues stateless Base64URL HMAC-SHA256 JWT tokens; zero session state stored in RAM."),
                 ("Order Service (:8082)", "Manages order lifecycle state machine (PLACED -> PREPARING -> OUT_FOR_DELIVERY -> DELIVERED)."),
                 ("Restaurant Service (:8083)", "Handles partner kitchen catalog, real-time item availability toggles, and menu CRUD."),
                 ("Payment Service (:8084)", "Independent financial transaction ledger connected to PostgreSQL with HikariCP pooling.")
             ],
             accent_color=COLOR_EMERALD)

    add_card(s7, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Key Architectural Advantages",
             [
                 ("Fault Isolation & High Availability", "If Payment Service experiences a transient DB lockup, Restaurant Browsing and Cart assembly remain 100% operational."),
                 ("Independent Elastic Scaling", "Restaurant catalog service can be replicated across 10 instances while Auth service runs on 2, optimizing cloud compute spend."),
                 ("Dynamic Zero-Configuration Routing", "Gateway uses Spring Cloud LoadBalancer to resolve `lb://RESTAURANT-SERVICE` without hardcoded IP dependencies."),
                 ("Role-Segregated Governance", "Strict JWT role validation guarantees Customers cannot alter menu pricing and Partners cannot tamper with platform audit logs.")
             ],
             accent_color=COLOR_INDIGO)

    # =========================================================================
    # SLIDE 8: WORKFLOW DIAGRAM & REQUEST LIFECYCLE
    # =========================================================================
    s8 = add_blank_slide(is_dark=False)
    add_header(s8, "System Flow & Topology", "7. CraveDash End-to-End Workflow Diagram", is_dark=False)

    add_card(s8, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "End-to-End Request Execution Steps",
             [
                 ("Step 1 • Client Request", "Browser sends REST request to API Gateway (`http://localhost:8000/api/...`) with Bearer JWT Token in Authorization header."),
                 ("Step 2 • Perimeter Security Check", "Gateway validates JWT cryptographic signature, expiry timestamp, and CORS cross-origin headers."),
                 ("Step 3 • Dynamic Instance Discovery", "Gateway queries Eureka Registry (`localhost:8761`) to fetch available healthy instances for target service (`lb://SERVICE-NAME`)."),
                 ("Step 4 • Client-Side Load Balancing", "Spring Cloud LoadBalancer selects optimal instance via Round-Robin and routes the HTTP request."),
                 ("Step 5 • Domain Logic & Isolated DB", "Microservice executes business logic against its dedicated schema (PostgreSQL/H2) and returns JSON."),
                 ("Step 6 • Non-Blocking Response", "Result streams back to client with low latency; client updates UI state reactively.")
             ],
             accent_color=COLOR_CYAN)

    add_card(s8, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Workflow Architecture Topology",
             [
                 ("Client Layer", "Modern Responsive Client (Customer / Partner / Admin View) • Zero build tool overhead."),
                 ("Perimeter Edge", "Spring Cloud Gateway (:8000) • Global CORS Filter • JWT Validation Filter."),
                 ("Discovery Engine", "Netflix Eureka Registry (:8761) • 30-Second Eviction Timer • Heartbeat Monitor."),
                 ("Service Mesh", "Auth (:8081) | Order (:8082) | Restaurant (:8083) | Payment (:8084)."),
                 ("Data Tier", "PostgreSQL 18 Datastore • HikariCP High-Throughput Connection Pool • In-Memory H2 Fallback."),
                 ("Zero Shared Memory", "Purely RESTful JSON payloads, fully compliant with Level 2 Richardson Maturity Model.")
             ],
             accent_color=COLOR_INDIGO)

    # =========================================================================
    # SLIDE 9: FRONTEND TECHNOLOGY STACK
    # =========================================================================
    s9 = add_blank_slide(is_dark=False)
    add_header(s9, "Client Technology Stack", "8. Frontend Technology Architecture", is_dark=False)

    add_card(s9, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Frontend Engineering Foundations",
             [
                 ("Semantic HTML5 Architecture", "Clean, accessible semantic layout structure with zero bloated UI library lock-in."),
                 ("Modern CSS3 & Glassmorphism", "Responsive flexbox and grid layouts, modern translucent glassmorphism aesthetics, dynamic theme accents."),
                 ("Pure Vanilla ES6+ Engine", "Asynchronous fetch pipelines, custom event delegation, modular code organization without heavy bundlers (Webpack/Vite)."),
                 ("Instant Cross-Browser Launch", "Opens directly in any modern browser (Chrome, Edge, Opera, Firefox) via native file protocol or static web server.")
             ],
             accent_color=COLOR_ORANGE)

    add_card(s9, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Advanced Frontend Features Built-in",
             [
                 ("Live Cryptographic JWT Inspector", "Visual Base64URL decoder displaying color-coded Header (Red), Payload (Purple), and Signature (Cyan) with 1-click clipboard copy."),
                 ("Multi-Portal Role Switcher", "Seamless role transitions for Customer (order flow), Restaurant Partner (kitchen menu CRUD), and Admin (system audit)."),
                 ("Visual Service Mesh Health Monitor", "Real-time heartbeat indicators pinging all 6 backend services and displaying green/red live statuses."),
                 ("Database Audit Explorer", "Built-in visual table inspector rendering PostgreSQL records directly inside the browser UI for easy defense verification.")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 10: BACKEND TECHNOLOGY STACK
    # =========================================================================
    s10 = add_blank_slide(is_dark=False)
    add_header(s10, "Server Technology Stack", "9. Backend & Distributed Infrastructure", is_dark=False)

    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Server Runtime & Frameworks",
             [
                 ("Java 25 LTS Runtime", "High-performance enterprise runtime leveraging modern compiler optimizations, virtual thread capabilities, and memory efficiency."),
                 ("Spring Boot 3.2.5", "Rapid microservice scaffolding, production-ready embedded Tomcat web containers, and automated health Actuators."),
                 ("Spring Cloud 2023.0.x", "Enterprise distributed system patterns: Spring Cloud Netflix Eureka for discovery and Spring Cloud Gateway for edge routing."),
                 ("Spring Data JPA & Hibernate 6.4", "Declarative repository interfaces, automatic schema generation, and prepared statement parameterization preventing SQL injection.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s10, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Database, Security & Tooling",
             [
                 ("PostgreSQL 18 Enterprise Database", "High-throughput ACID-compliant relational datastore configured with dedicated `mydb` database."),
                 ("HikariCP Connection Pool", "Zero-overhead connection pooling with sub-millisecond connection acquisition for heavy concurrency."),
                 ("JJWT 0.11.5 Cryptographic Library", "RFC-7519 compliant JSON Web Token generation and HMAC-SHA256 signature verification."),
                 ("Spring Tool Suite (STS) & Maven", "Complete development and dependency management pipeline supporting single-click service orchestration.")
             ],
             accent_color=COLOR_CYAN)

    # =========================================================================
    # SLIDE 11: PROPOSED ALGORITHM 1: LOAD BALANCING
    # =========================================================================
    s11 = add_blank_slide(is_dark=False)
    add_header(s11, "Algorithm Specification", "10. Proposed Algorithm 1: Dynamic Load Balancing", is_dark=False)

    add_card(s11, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Health-Aware Round-Robin Balancing",
             [
                 ("Algorithmic Objective", "Distribute incoming client requests uniformly across all healthy registered service instances while automatically bypassing failed or lagging nodes."),
                 ("Instance Registry Filtering", "Algorithm continuously polls Eureka registry cache: filters out any instance whose status is not strictly `UP`."),
                 ("Atomic State Counter", "Maintains an `AtomicInteger` index to ensure thread-safe round-robin selection under high concurrency without synchronized blocking locks."),
                 ("Time Complexity", "Deterministic O(1) constant time instance resolution with zero overhead on request latency.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s11, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Formal Algorithmic Steps",
             [
                 ("Input", "Registered instance set S = {inst_1, inst_2, ..., inst_n} fetched from Eureka Discovery Client."),
                 ("Step 1 • Health Filter", "Compute active pool: S_active = {inst in S | inst.getStatus() == UP}."),
                 ("Step 2 • Empty Pool Fallback", "If S_active is empty, trigger Circuit Breaker fallback or return 503 Service Unavailable."),
                 ("Step 3 • Atomic Index Pointer", "nextIndex = (atomicCounter.incrementAndGet() & 0x7FFFFFFF) % S_active.size()."),
                 ("Step 4 • Target Dispatch", "selectedInstance = S_active.get(nextIndex); forward HTTP request to selectedInstance.getURI()."),
                 ("Output", "Balanced HTTP request forwarding with automatic failover recovery.")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 12: PROPOSED ALGORITHM 2: STATELESS JWT AUTH
    # =========================================================================
    s12 = add_blank_slide(is_dark=False)
    add_header(s12, "Algorithm Specification", "11. Proposed Algorithm 2: Cryptographic JWT Authentication", is_dark=False)

    add_card(s12, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "HMAC-SHA256 Token Verification",
             [
                 ("Algorithmic Objective", "Verify caller identity and validate role permissions in under 1 millisecond without making synchronous database roundtrips."),
                 ("Cryptographic Triplet", "Token = Base64URL(Header) + '.' + Base64URL(Payload) + '.' + Base64URL(Signature)."),
                 ("Mathematical Signature", "Signature = HMAC_SHA256(Base64URL(Header) + '.' + Base64URL(Payload), SecretKey)."),
                 ("Tamper Resistance", "Any single-bit modification to user ID or role invalidates the cryptographic signature immediately, triggering rejection.")
             ],
             accent_color=COLOR_CYAN)

    add_card(s12, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Token Verification & RBAC Pipeline",
             [
                 ("Step 1 • Header Extraction", "Extract Bearer token from incoming request HTTP header: `Authorization: Bearer <token>`."),
                 ("Step 2 • Signature Re-computation", "Re-compute HMAC-SHA256 on received Header and Payload using the server secret key; compare with incoming Signature."),
                 ("Step 3 • Expiry Check", "Extract `exp` claim from Payload; verify `currentTimeMillis() < exp`. If expired, return HTTP 401 Unauthorized."),
                 ("Step 4 • Role-Based Access Control", "Extract `roles` claim. Validate if user has required permission (e.g., `ROLE_RESTAURANT_OWNER` for menu modifications)."),
                 ("Step 5 • Request Forwarding", "Inject authenticated user principal into downstream request context and proceed.")
             ],
             accent_color=COLOR_INDIGO)

    # =========================================================================
    # SLIDE 13: PROPOSED ALGORITHM 3: HYPERLOCAL DISPATCH
    # =========================================================================
    s13 = add_blank_slide(is_dark=False)
    add_header(s13, "Algorithm Specification", "12. Proposed Algorithm 3: Hyperlocal Dispatch & Dynamic ETA", is_dark=False)

    add_card(s13, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Dynamic ETA & Kitchen Load Modeling",
             [
                 ("Algorithmic Objective", "Accurately predict customer delivery time by dynamically factoring kitchen order queues and geographical transit distance."),
                 ("Total Time Equation", "ETA_total = T_prep + T_transit + T_buffer (where T_buffer = 5 mins weather/handoff buffer)."),
                 ("Queue-Aware Prep Time", "T_prep = BasePrepTime * (1 + alpha * ActiveOrders) where alpha = 0.12 scaling factor."),
                 ("Dynamic Realism", "When kitchen orders surge from 2 to 10, preparation time dynamically adjusts from 20 mins to 44 mins, preventing driver queue wait times.")
             ],
             accent_color=COLOR_ORANGE)

    add_card(s13, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Haversine Geolocation Transit Model",
             [
                 ("Great-Circle Distance", "Computes spherical distance d between Restaurant (lat1, lon1) and Customer (lat2, lon2) using the Haversine formula."),
                 ("Haversine Formula", "a = sin^2(delta_lat/2) + cos(lat1)*cos(lat2)*sin^2(delta_lon/2); d = 2 * R * atan2(sqrt(a), sqrt(1-a))."),
                 ("Transit Calculation", "T_transit = (d / V_avg) * 60 minutes, where V_avg = 22 km/h average urban two-wheeler speed."),
                 ("Dispatch Assignment", "Assigns closest available delivery partner whose calculated arrival synchronizes precisely with kitchen preparation completion.")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 14: CORE PROJECT MODULES & SERVICES
    # =========================================================================
    s14 = add_blank_slide(is_dark=False)
    add_header(s14, "Implementation Modules", "13. Project Modules & Microservice Roles", is_dark=False)

    w_g = Inches(3.7)
    h_g = Inches(2.35)
    
    # Top Row
    add_card(s14, Inches(0.8), Inches(1.8), w_g, h_g,
             "Eureka Server (:8761)",
             [
                 ("Role", "Service Registry & Discovery"),
                 ("Function", "Monitors service heartbeats; dynamically provisions routing endpoints.")
             ],
             accent_color=COLOR_CYAN)

    add_card(s14, Inches(4.8), Inches(1.8), w_g, h_g,
             "API Gateway (:8000)",
             [
                 ("Role", "Perimeter Edge Router"),
                 ("Function", "Handles CORS, routes `/api/**` paths to Eureka microservice names via load balancing.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s14, Inches(8.8), Inches(1.8), w_g, h_g,
             "Auth Service (:8081)",
             [
                 ("Role", "Authentication & JWT"),
                 ("Function", "Manages user signups, BCrypt password hashing, and token issuing.")
             ],
             accent_color=COLOR_EMERALD)

    # Bottom Row
    add_card(s14, Inches(0.8), Inches(4.45), w_g, h_g,
             "Order Service (:8082)",
             [
                 ("Role", "Order Lifecycle Engine"),
                 ("Function", "Coordinates checkout, status transitions, and customer history.")
             ],
             accent_color=COLOR_ORANGE)

    add_card(s14, Inches(4.8), Inches(4.45), w_g, h_g,
             "Restaurant Service (:8083)",
             [
                 ("Role", "Catalog & Kitchen CRUD"),
                 ("Function", "Manages restaurant listings, item creation, pricing, and availability toggles.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s14, Inches(8.8), Inches(4.45), w_g, h_g,
             "Payment Service (:8084)",
             [
                 ("Role", "Transaction Ledger"),
                 ("Function", "Manages financial settlement records, PostgreSQL persistence, and mock gateway.")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 15: SECURITY ARCHITECTURE & RBAC
    # =========================================================================
    s15 = add_blank_slide(is_dark=False)
    add_header(s15, "Security & Governance", "14. Security Architecture & Role-Based Access Control", is_dark=False)

    add_card(s15, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Multi-Tier Role Governance",
             [
                 ("Customer Role", "Permissions: Register, authenticate, view active restaurant menus, add items to cart, place orders, and review personal order history."),
                 ("Restaurant Partner Role", "Permissions: Authenticate with Partner credentials, manage kitchen menu items (Create, Read, Update, Delete), toggle availability, view kitchen revenue."),
                 ("Platform Admin Role", "Permissions: Full system oversight, direct database table inspection, real-time service mesh heartbeat audit, and cross-service monitoring."),
                 ("Principle of Least Privilege", "Strict enforcement ensures users can never access or modify resources outside their cryptographically verified role boundary.")
             ],
             accent_color=COLOR_INDIGO)

    add_card(s15, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Defensive Security Implementations",
             [
                 ("BCrypt Password Hashing", "Zero plain-text password storage; uses salted multi-round adaptive hashing resistant to rainbow table attacks."),
                 ("Perimeter CORS Protection", "API Gateway centrally enforces Cross-Origin Resource Sharing headers, whitelisting authorized origins and methods."),
                 ("SQL Injection Prevention", "All database operations execute via Spring Data JPA prepared statements and parameterized Hibernate queries."),
                 ("No Shared Storage Exploits", "Services run in isolated JVM processes with separate connection pools; compromised service cannot access peer databases.")
             ],
             accent_color=COLOR_EMERALD)

    # =========================================================================
    # SLIDE 16: REVIEW 2 VERIFICATION & RUBRICS COMPLIANCE
    # =========================================================================
    s16 = add_blank_slide(is_dark=False)
    add_header(s16, "Experimental Defense", "15. Verification Results & Review 2 Rubrics Compliance", is_dark=False)

    w_rub = Inches(2.75)
    h_rub = Inches(5.0)

    add_card(s16, Inches(0.8), Inches(1.8), w_rub, h_rub,
             "Rubric 1: Microservices",
             [
                 ("Status", "100% Fully Implemented"),
                 ("Verification", "All 6 services running concurrently in Spring Tool Suite (STS) Boot Dashboard with green active arrows."),
                 ("Proof Point", "Independent JVM processes running on ports 8761, 8000, 8081, 8082, 8083, and 8084.")
             ],
             accent_color=COLOR_EMERALD,
             subtitle="Autonomous Service Mesh")

    add_card(s16, Inches(3.75), Inches(1.8), w_rub, h_rub,
             "Rubric 2: JWT Auth",
             [
                 ("Status", "100% Fully Implemented"),
                 ("Verification", "Complete token lifecycle verified via live Base64URL JWT Inspector."),
                 ("Proof Point", "Color-coded cryptographic strings (Header, Payload, Signature) generated by Auth Service and validated at Gateway.")
             ],
             accent_color=COLOR_CYAN,
             subtitle="Stateless Authentication")

    add_card(s16, Inches(6.7), Inches(1.8), w_rub, h_rub,
             "Rubric 3: CRUD & LB",
             [
                 ("Status", "100% Fully Implemented"),
                 ("Verification", "Full Menu CRUD (Add Dish, Edit Price, Toggle Item) and dynamic load-balanced request routing."),
                 ("Proof Point", "Eureka-driven routing via `lb://` protocol; zero hardcoded IP endpoints in client.")
             ],
             accent_color=COLOR_INDIGO,
             subtitle="Catalog CRUD & Routing")

    add_card(s16, Inches(9.65), Inches(1.8), w_rub, h_rub,
             "Rubric 4: MooC Progress",
             [
                 ("Status", "100% Completed"),
                 ("Verification", "Completed recognized professional courses in Cloud Computing & Microservices Architecture."),
                 ("Proof Point", "Verified course certificates ready for submission and examiner evaluation.")
             ],
             accent_color=COLOR_ORANGE,
             subtitle="Certification Milestone")

    # =========================================================================
    # SLIDE 17: CONCLUSION & FUTURE WORK (Dark Theme)
    # =========================================================================
    s17 = add_blank_slide(is_dark=True)
    add_header(s17, "Project Evaluation & Roadmap", "16. Conclusion & Future Enhancements", is_dark=True)

    add_card(s17, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Project Conclusion & Summary",
             [
                 ("Architectural Transformation", "Successfully demonstrated the migration of a legacy food delivery architecture into a decoupled, fault-tolerant SOA microservice ecosystem."),
                 ("Reliability & Scalability", "Demonstrated that individual service failures no longer cascade into total system downtime, verifying high availability."),
                 ("Cryptographic Integrity", "Proven that stateless JWT verification provides sub-millisecond edge security while reducing database load to absolute zero."),
                 ("Academic Defense Readiness", "All 4 deliverables and rubrics of Review 2 fully implemented, verified, and operational.")
             ],
             is_dark=True,
             accent_color=COLOR_EMERALD)

    add_card(s17, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0),
             "Future Engineering Scope",
             [
                 ("Event-Driven Architecture", "Integrate Apache Kafka for distributed asynchronous event streaming (e.g., `OrderPlacedEvent`, `PaymentSettledEvent`)."),
                 ("Distributed Caching", "Deploy Redis Cache in front of Restaurant Service to achieve sub-millisecond menu catalog reads during flash sales."),
                 ("Container Orchestration", "Package microservices into lightweight Docker images and deploy onto Kubernetes (K8s) clusters with Horizontal Pod Autoscaling (HPA)."),
                 ("Telemetry & Distributed Tracing", "Implement OpenTelemetry and Zipkin / Prometheus to visualize cross-service call latencies and distributed trace spans.")
             ],
             is_dark=True,
             accent_color=COLOR_CYAN)

    # Save presentation
    output_path = r"C:\Users\msroh\.gemini\antigravity\scratch\cravedash-engine\CraveDash_Review_2_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation successfully created with {len(prs.slides)} slides at: {output_path}")

if __name__ == '__main__':
    build_presentation()
