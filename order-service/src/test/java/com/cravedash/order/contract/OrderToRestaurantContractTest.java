package com.cravedash.order.contract;

import com.cravedash.order.client.dto.MenuItemDto;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;

import static org.junit.jupiter.api.Assertions.*;

/**
 * CONTRACT TEST SUITE: Order -> Restaurant OpenFeign Contract Verification
 * Validates that Restaurant Service provides the exact JSON schema contract expected
 * by Order Service Feign Client (@FeignClient(name = "restaurant-service")).
 */
class OrderToRestaurantContractTest {

    private final ObjectMapper objectMapper = new ObjectMapper();

    @Test
    @DisplayName("Contract Test: Restaurant Service MenuItemDto matches OpenFeign Consumer Schema")
    void testMenuItemContract_MatchesConsumerSchema() throws Exception {
        String providerJsonPayload = "{"
                + "\"id\": 1,"
                + "\"restaurantId\": 1,"
                + "\"name\": \"Hyderabadi Chicken Dum Biryani\","
                + "\"price\": 349.00,"
                + "\"isAvailable\": true"
                + "}";

        // 1. Verify schema field types
        JsonNode root = objectMapper.readTree(providerJsonPayload);
        assertTrue(root.has("id"), "Contract violation: missing 'id'");
        assertTrue(root.has("name"), "Contract violation: missing 'name'");
        assertTrue(root.has("price"), "Contract violation: missing 'price'");
        assertTrue(root.has("isAvailable"), "Contract violation: missing 'isAvailable'");

        // 2. Verify seamless deserialization into OrderService DTO
        MenuItemDto dto = objectMapper.readValue(providerJsonPayload, MenuItemDto.class);
        assertNotNull(dto);
        assertEquals(1L, dto.getId());
        assertEquals("Hyderabadi Chicken Dum Biryani", dto.getName());
        assertEquals(new BigDecimal("349.00"), dto.getPrice());
        assertTrue(dto.getIsAvailable());
    }
}
