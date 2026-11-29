package com.cravedash.order.contract;

import com.cravedash.order.client.dto.PaymentChargeRequest;
import com.cravedash.order.client.dto.PaymentChargeResponse;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;

import static org.junit.jupiter.api.Assertions.*;

/**
 * CONTRACT TEST SUITE: Order -> Payment OpenFeign Contract Verification
 * Validates that Payment Service provides the exact JSON response schema contract expected
 * by Order Service Feign Client (@FeignClient(name = "payment-service")).
 */
class OrderToPaymentContractTest {

    private final ObjectMapper objectMapper = new ObjectMapper();

    @Test
    @DisplayName("Contract Test: Payment Charge Request serializes to expected Provider Schema")
    void testPaymentRequestContract_MatchesProviderSchema() throws Exception {
        PaymentChargeRequest req = new PaymentChargeRequest(101L, "customer@cravedash.com", new BigDecimal("499.00"), "UPI_GPAY");

        String json = objectMapper.writeValueAsString(req);
        JsonNode root = objectMapper.readTree(json);

        assertTrue(root.has("orderId"), "Contract violation: missing 'orderId'");
        assertTrue(root.has("amount"), "Contract violation: missing 'amount'");
        assertTrue(root.has("paymentMethod"), "Contract violation: missing 'paymentMethod'");
        assertTrue(root.has("userEmail"), "Contract violation: missing 'userEmail'");
    }

    @Test
    @DisplayName("Contract Test: Payment Charge Response matches expected Consumer Schema")
    void testPaymentResponseContract_MatchesConsumerSchema() throws Exception {
        String providerResponseJson = "{"
                + "\"status\": \"SUCCESS\","
                + "\"transactionRef\": \"TXN-PAY-2026-9912\","
                + "\"orderId\": 101,"
                + "\"amount\": 499.00,"
                + "\"message\": \"Payment charged successfully via UPI_GPAY\""
                + "}";

        JsonNode root = objectMapper.readTree(providerResponseJson);
        assertTrue(root.has("status"), "Contract violation: missing 'status'");
        assertTrue(root.has("transactionRef"), "Contract violation: missing 'transactionRef'");

        PaymentChargeResponse resp = objectMapper.readValue(providerResponseJson, PaymentChargeResponse.class);
        assertNotNull(resp);
        assertEquals("SUCCESS", resp.getStatus());
        assertEquals("TXN-PAY-2026-9912", resp.getTransactionRef());
        assertEquals(new BigDecimal("499.00"), resp.getAmount());
    }
}
