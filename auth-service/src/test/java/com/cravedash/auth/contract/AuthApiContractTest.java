package com.cravedash.auth.contract;

import com.cravedash.auth.dto.AuthResponse;
import com.cravedash.auth.dto.LoginRequest;
import com.cravedash.auth.dto.RegisterRequest;
import com.cravedash.auth.entity.Role;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/**
 * CONTRACT TEST SUITE: Consumer-Driven API Contract Verification
 * In SOA / Microservices, Contract Testing guarantees that the API Provider (Auth Service)
 * strictly adheres to the Schema Contract expected by Consumers (API Gateway and Web Clients).
 */
class AuthApiContractTest {

    private final ObjectMapper objectMapper = new ObjectMapper();

    @Test
    @DisplayName("Contract Test: AuthResponse complies with API Gateway / Frontend Consumer Contract Schema")
    void testAuthResponseContract_MatchesConsumerSchema() throws Exception {
        AuthResponse response = new AuthResponse(
                "eyJhbGciOiJIUzI1NiJ9.mockToken",
                101L,
                "rahul@cravedash.com",
                "Rahul Sharma",
                Role.CUSTOMER,
                "Login successful"
        );

        String json = objectMapper.writeValueAsString(response);
        JsonNode root = objectMapper.readTree(json);

        // Verify required contract schema fields and data types
        assertTrue(root.has("token"), "Contract violation: missing 'token'");
        assertTrue(root.get("token").isTextual(), "Contract violation: 'token' must be string");

        assertTrue(root.has("userId"), "Contract violation: missing 'userId'");
        assertTrue(root.get("userId").isNumber(), "Contract violation: 'userId' must be number");

        assertTrue(root.has("email"), "Contract violation: missing 'email'");
        assertTrue(root.get("email").isTextual(), "Contract violation: 'email' must be string");

        assertTrue(root.has("fullName"), "Contract violation: missing 'fullName'");
        assertTrue(root.get("fullName").isTextual(), "Contract violation: 'fullName' must be string");

        assertTrue(root.has("role"), "Contract violation: missing 'role'");
        assertTrue(root.get("role").isTextual(), "Contract violation: 'role' must be string");

        assertTrue(root.has("message"), "Contract violation: missing 'message'");
    }

    @Test
    @DisplayName("Contract Test: LoginRequest complies with incoming Consumer Contract Schema")
    void testLoginRequestContract_MatchesConsumerSchema() throws Exception {
        String consumerPayload = "{\"email\":\"customer@cravedash.com\",\"password\":\"customer123\"}";
        LoginRequest req = objectMapper.readValue(consumerPayload, LoginRequest.class);

        assertEquals("customer@cravedash.com", req.getEmail());
        assertEquals("customer123", req.getPassword());
    }

    @Test
    @DisplayName("Contract Test: RegisterRequest complies with incoming Consumer Contract Schema")
    void testRegisterRequestContract_MatchesConsumerSchema() throws Exception {
        String consumerPayload = "{\"fullName\":\"Rahul Sharma\",\"email\":\"rahul@cravedash.com\",\"password\":\"pass123\",\"role\":\"CUSTOMER\"}";
        RegisterRequest req = objectMapper.readValue(consumerPayload, RegisterRequest.class);

        assertEquals("Rahul Sharma", req.getFullName());
        assertEquals("rahul@cravedash.com", req.getEmail());
        assertEquals(Role.CUSTOMER, req.getRole());
    }
}
