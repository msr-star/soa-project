package com.cravedash.restaurant.contract;

import com.cravedash.restaurant.entity.MenuItem;
import com.cravedash.restaurant.entity.Restaurant;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;

import static org.junit.jupiter.api.Assertions.*;

/**
 * CONTRACT TEST SUITE: Restaurant API Provider Contract Schema Verification
 * Validates that Restaurant Service entities serialize to the exact JSON contract schema
 * expected by downstream consumers (Order Service OpenFeign and Web Clients).
 */
class RestaurantApiContractTest {

    private final ObjectMapper objectMapper = new ObjectMapper().findAndRegisterModules();

    @Test
    @DisplayName("Contract Test: Restaurant entity complies with Consumer API Schema Contract")
    void testRestaurantContract_MatchesConsumerSchema() throws Exception {
        Restaurant restaurant = new Restaurant(
                "Bawarchi Biryani & Kebab Palace",
                "Hyderabadi, Mughlai, Indian",
                "Plot 42, Jubilee Hills",
                "+91 98765 43210",
                4.8,
                "https://example.com/img.jpg",
                true,
                "owner@cravedash.com"
        );
        restaurant.setId(1L);

        String json = objectMapper.writeValueAsString(restaurant);
        JsonNode root = objectMapper.readTree(json);

        assertTrue(root.has("id"), "Contract violation: missing 'id'");
        assertTrue(root.has("name"), "Contract violation: missing 'name'");
        assertTrue(root.has("cuisine"), "Contract violation: missing 'cuisine'");
        assertTrue(root.has("rating"), "Contract violation: missing 'rating'");
        assertTrue(root.has("isOpen"), "Contract violation: missing 'isOpen'");
    }

    @Test
    @DisplayName("Contract Test: MenuItem entity complies with OrderService OpenFeign Contract Schema")
    void testMenuItemContract_MatchesConsumerSchema() throws Exception {
        MenuItem item = new MenuItem(
                1L,
                "Chicken Biryani",
                "Classic aromatic rice",
                new BigDecimal("349.00"),
                "Main Course",
                false,
                true,
                "https://example.com/biryani.jpg"
        );
        item.setId(10L);

        String json = objectMapper.writeValueAsString(item);
        JsonNode root = objectMapper.readTree(json);

        assertTrue(root.has("id"), "Contract violation: missing 'id'");
        assertTrue(root.has("restaurantId"), "Contract violation: missing 'restaurantId'");
        assertTrue(root.has("name"), "Contract violation: missing 'name'");
        assertTrue(root.has("price"), "Contract violation: missing 'price'");
        assertTrue(root.has("isAvailable"), "Contract violation: missing 'isAvailable'");
    }
}
