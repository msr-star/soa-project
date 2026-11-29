package com.cravedash.restaurant.unit;

import com.cravedash.restaurant.dto.MenuItemRequest;
import com.cravedash.restaurant.entity.MenuItem;
import com.cravedash.restaurant.repository.MenuItemRepository;
import com.cravedash.restaurant.repository.RestaurantRepository;
import com.cravedash.restaurant.service.RestaurantService;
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
 * UNIT TEST SUITE: RestaurantService Isolated Business Logic Tests
 * Tests CRUD menu operations, database insertions, deletions, and stock toggle logic.
 */
@ExtendWith(MockitoExtension.class)
class RestaurantServiceUnitTest {

    @Mock
    private RestaurantRepository restaurantRepository;

    @Mock
    private MenuItemRepository menuItemRepository;

    @InjectMocks
    private RestaurantService restaurantService;

    private MenuItem testDish;

    @BeforeEach
    void setUp() {
        testDish = new MenuItem(1L, "Paneer Butter Masala", "Cottage cheese in rich tomato gravy", new BigDecimal("280.00"), "Curry", true, true, "img.jpg");
        testDish.setId(50L);
    }

    @Test
    @DisplayName("Unit Test: Add new menu dish (INSERT) into database")
    void testAddMenuItem_Success() {
        MenuItemRequest req = new MenuItemRequest();
        req.setName("Paneer Butter Masala");
        req.setDescription("Cottage cheese gravy");
        req.setPrice(new BigDecimal("280.00"));
        req.setCategory("Curry");
        req.setIsVeg(true);
        req.setIsAvailable(true);

        when(restaurantRepository.existsById(1L)).thenReturn(true);
        when(menuItemRepository.save(any(MenuItem.class))).thenReturn(testDish);

        MenuItem created = restaurantService.addMenuItem(1L, req);

        assertNotNull(created);
        assertEquals("Paneer Butter Masala", created.getName());
        assertTrue(created.getIsVeg());
        verify(menuItemRepository, times(1)).save(any(MenuItem.class));
    }

    @Test
    @DisplayName("Unit Test: Add menu dish fails when restaurant does not exist")
    void testAddMenuItem_UnknownRestaurant_ThrowsException() {
        MenuItemRequest req = new MenuItemRequest();
        req.setName("Dish");
        req.setPrice(new BigDecimal("100.00"));

        when(restaurantRepository.existsById(999L)).thenReturn(false);

        assertThrows(IllegalArgumentException.class, () -> restaurantService.addMenuItem(999L, req));
        verify(menuItemRepository, never()).save(any(MenuItem.class));
    }

    @Test
    @DisplayName("Unit Test: Delete menu dish (DELETE) from database")
    void testDeleteMenuItem_Success() {
        when(menuItemRepository.existsById(50L)).thenReturn(true);

        restaurantService.deleteMenuItem(50L);

        verify(menuItemRepository, times(1)).deleteById(50L);
    }

    @Test
    @DisplayName("Unit Test: Toggle dish availability (UPDATE stock status)")
    void testToggleAvailability_Success() {
        when(menuItemRepository.findById(50L)).thenReturn(Optional.of(testDish));
        when(menuItemRepository.save(any(MenuItem.class))).thenAnswer(i -> i.getArgument(0));

        MenuItem toggled = restaurantService.toggleAvailability(50L);

        assertFalse(toggled.getIsAvailable(), "Available should toggle from true to false");
        verify(menuItemRepository, times(1)).save(testDish);
    }
}
