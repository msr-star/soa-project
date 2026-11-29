package com.cravedash.order.unit;

import com.cravedash.order.entity.Order;
import com.cravedash.order.entity.OrderStatus;
import com.cravedash.order.repository.OrderItemRepository;
import com.cravedash.order.repository.OrderRepository;
import com.cravedash.order.service.OrderService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

/**
 * UNIT TEST SUITE: OrderService Isolated Business Logic Tests
 * Tests Order state machine progression, Role-Based Access Control (RBAC),
 * and IDOR authorization boundaries.
 */
@ExtendWith(MockitoExtension.class)
class OrderServiceUnitTest {

    @Mock
    private OrderRepository orderRepository;

    @Mock
    private OrderItemRepository orderItemRepository;

    @InjectMocks
    private OrderService orderService;

    private Order testOrder;

    @BeforeEach
    void setUp() {
        testOrder = new Order(
                "ORD-9999",
                "customer@cravedash.com",
                1L,
                "Bawarchi Biryani & Kebab Palace",
                new BigDecimal("499.00"),
                OrderStatus.CONFIRMED,
                "Hostel Block 4, Room 210",
                "UPI_PAYTM",
                "TXN-8888"
        );
        testOrder.setId(100L);
    }

    @Test
    @DisplayName("Unit Test: Restaurant Owner can advance order status in KDS (RBAC)")
    void testUpdateOrderStatus_OwnerRole_Success() {
        when(orderRepository.findById(100L)).thenReturn(Optional.of(testOrder));
        when(orderRepository.save(any(Order.class))).thenAnswer(invocation -> invocation.getArgument(0));

        Order updated = orderService.updateOrderStatus(100L, OrderStatus.PREPARING, "RESTAURANT_OWNER");

        assertNotNull(updated);
        assertEquals(OrderStatus.PREPARING, updated.getStatus());
        verify(orderRepository, times(1)).save(testOrder);
    }

    @Test
    @DisplayName("Unit Test: Customer cannot advance order status (RBAC Enforcement)")
    void testUpdateOrderStatus_CustomerRole_ThrowsAccessDenied() {
        assertThrows(IllegalArgumentException.class, () ->
                orderService.updateOrderStatus(100L, OrderStatus.OUT_FOR_DELIVERY, "CUSTOMER")
        );
        verify(orderRepository, never()).save(any(Order.class));
    }

    @Test
    @DisplayName("Unit Test: Customer can cancel their own order (IDOR Verification)")
    void testCancelOrder_ByOwner_Success() {
        when(orderRepository.findById(100L)).thenReturn(Optional.of(testOrder));

        orderService.cancelAndDeleteOrder(100L, "customer@cravedash.com", "CUSTOMER");

        verify(orderItemRepository, times(1)).deleteByOrderId(100L);
        verify(orderRepository, times(1)).deleteById(100L);
    }

    @Test
    @DisplayName("Unit Test: Malicious user cannot cancel another customer's order (IDOR Protection)")
    void testCancelOrder_DifferentUser_ThrowsAccessDenied() {
        when(orderRepository.findById(100L)).thenReturn(Optional.of(testOrder));

        assertThrows(IllegalArgumentException.class, () ->
                orderService.cancelAndDeleteOrder(100L, "attacker@hack.com", "CUSTOMER")
        );
        verify(orderRepository, never()).deleteById(anyLong());
    }
}
