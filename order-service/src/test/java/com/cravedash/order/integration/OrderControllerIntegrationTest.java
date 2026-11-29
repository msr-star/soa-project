package com.cravedash.order.integration;

import com.cravedash.order.controller.OrderController;
import com.cravedash.order.entity.Order;
import com.cravedash.order.entity.OrderStatus;
import com.cravedash.order.service.OrderService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.math.BigDecimal;
import java.util.List;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

/**
 * INTEGRATION TEST SUITE: OrderController HTTP Endpoint Integration
 * Tests REST request routing, parameter passing, and HTTP status code responses.
 */
class OrderControllerIntegrationTest {

    private MockMvc mockMvc;

    static class StubOrderService extends OrderService {
        public StubOrderService() {
            super(null, null, null, null);
        }

        @Override
        public List<Order> getOrdersByUser(String targetEmail, String callerEmail, String callerRole) {
            Order o = new Order("ORD-101", targetEmail, 1L, "Bawarchi Palace", new BigDecimal("350.00"), OrderStatus.CONFIRMED, "Campus", "UPI", "TXN-1");
            o.setId(101L);
            return List.of(o);
        }

        @Override
        public void cancelAndDeleteOrder(Long id, String callerEmail, String callerRole) {
            // Success
        }

        @Override
        public Order updateOrderStatus(Long id, OrderStatus newStatus, String callerRole) {
            Order o = new Order("ORD-101", "cust@cravedash.com", 1L, "Bawarchi Palace", new BigDecimal("350.00"), newStatus, "Campus", "UPI", "TXN-1");
            o.setId(id);
            return o;
        }
    }

    @BeforeEach
    void setUp() {
        OrderController controller = new OrderController(new StubOrderService());
        mockMvc = MockMvcBuilders.standaloneSetup(controller).build();
    }

    @Test
    @DisplayName("Integration Test: GET /api/orders/user/{email} returns 200 OK and orders array")
    void testGetOrdersByUser_Returns200OK() throws Exception {
        mockMvc.perform(get("/api/orders/user/customer@cravedash.com")
                        .header("X-User-Email", "customer@cravedash.com")
                        .header("X-User-Role", "CUSTOMER"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].orderNumber").value("ORD-101"))
                .andExpect(jsonPath("$[0].userEmail").value("customer@cravedash.com"));
    }

    @Test
    @DisplayName("Integration Test: DELETE /api/orders/{id} executes deletion and returns 200 OK")
    void testCancelOrder_Returns200OK() throws Exception {
        mockMvc.perform(delete("/api/orders/101")
                        .header("X-User-Email", "customer@cravedash.com")
                        .header("X-User-Role", "CUSTOMER"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.success").value(true));
    }

    @Test
    @DisplayName("Integration Test: PATCH /api/orders/{id}/status updates state and returns 200 OK")
    void testUpdateStatus_ReturnsUpdatedOrder() throws Exception {
        mockMvc.perform(patch("/api/orders/101/status")
                        .param("status", "PREPARING")
                        .header("X-User-Role", "RESTAURANT_OWNER"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("PREPARING"));
    }
}
