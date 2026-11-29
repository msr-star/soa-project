package com.cravedash.restaurant.integration;

import com.cravedash.restaurant.controller.RestaurantController;
import com.cravedash.restaurant.entity.MenuItem;
import com.cravedash.restaurant.entity.Restaurant;
import com.cravedash.restaurant.service.RestaurantService;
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
 * INTEGRATION TEST SUITE: RestaurantController HTTP Endpoint Integration
 * Tests REST endpoints for viewing kitchens, menus, and dish deletion.
 */
class RestaurantControllerIntegrationTest {

    private MockMvc mockMvc;

    static class StubRestaurantService extends RestaurantService {
        public StubRestaurantService() {
            super(null, null);
        }

        @Override
        public List<Restaurant> getAllRestaurants() {
            Restaurant r = new Restaurant("Bawarchi Palace", "Hyderabadi", "Jubilee Hills", "9876543210", 4.8, "img.jpg", true, "owner@cravedash.com");
            r.setId(1L);
            return List.of(r);
        }

        @Override
        public List<MenuItem> getMenuItems(Long restaurantId) {
            MenuItem m = new MenuItem(restaurantId, "Mutton Biryani", "Fragrant rice", new BigDecimal("399.00"), "Biryani", false, true, "img.jpg");
            m.setId(10L);
            return List.of(m);
        }

        @Override
        public void deleteMenuItem(Long itemId) {
            // Success
        }
    }

    @BeforeEach
    void setUp() {
        RestaurantController controller = new RestaurantController(new StubRestaurantService());
        mockMvc = MockMvcBuilders.standaloneSetup(controller).build();
    }

    @Test
    @DisplayName("Integration Test: GET /api/restaurants returns 200 OK and restaurant list")
    void testGetAllRestaurants_Returns200OK() throws Exception {
        mockMvc.perform(get("/api/restaurants"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].name").value("Bawarchi Palace"))
                .andExpect(jsonPath("$[0].cuisine").value("Hyderabadi"));
    }

    @Test
    @DisplayName("Integration Test: GET /api/restaurants/{id}/items returns 200 OK and menu items")
    void testGetMenuItems_Returns200OK() throws Exception {
        mockMvc.perform(get("/api/restaurants/1/items"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].name").value("Mutton Biryani"))
                .andExpect(jsonPath("$[0].price").value(399.00));
    }

    @Test
    @DisplayName("Integration Test: DELETE /api/restaurants/items/{id} by Owner returns 200 OK")
    void testDeleteMenuItem_ByOwner_Returns200OK() throws Exception {
        mockMvc.perform(delete("/api/restaurants/items/10")
                        .header("X-User-Role", "RESTAURANT_OWNER"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.success").value(true));
    }

    @Test
    @DisplayName("Integration Test: DELETE /api/restaurants/items/{id} by Customer returns 403 Forbidden")
    void testDeleteMenuItem_ByCustomer_Returns403() throws Exception {
        mockMvc.perform(delete("/api/restaurants/items/10")
                        .header("X-User-Role", "CUSTOMER"))
                .andExpect(status().isForbidden());
    }
}
